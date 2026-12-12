#include <errno.h>
#include <stdbool.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "common.h"
#include "error.h"
#include "linenoise.h"
#include "lsp.h"
#include "vm.h"

// --- GLOBAL FLAGS ---
bool printAstFlag = false;
bool printScanFlag = false;
bool printBytecodeFlag = false;
bool printSigTrieFlag = false;
bool noRunFlag = false;
bool isReplMode = false;

// --- THE SMART PROMPT CALCULATOR ---
static int calculateBlockDepth(const char *source) {
  initScanner(source, 1);
  int blockDepth = 0;
  int bracketDepth = 0;
  int braceDepth = 0;
  Token token = scanToken();
  Token lastToken = token;

  while (token.type != TOKEN_EOF) {
    if (token.type == TOKEN_LEFT_BRACE)
      braceDepth++;
    else if (token.type == TOKEN_RIGHT_BRACE)
      braceDepth--;
    else if (token.type == TOKEN_LEFT_BRACKET)
      bracketDepth++;
    else if (token.type == TOKEN_RIGHT_BRACKET)
      bracketDepth--;
    else if (token.type == TOKEN_END) {
      if (bracketDepth == 0) {
        blockDepth--;
      }
    } else if (token.type == TOKEN_COLON) {
      // The Colon Rule
      const char *p = scanner.current;
      while (*p == ' ' || *p == '\t' || *p == '\r')
        p++;
      if (*p == '\n' || *p == '\0' || *p == '#') {
        blockDepth++;
      }
    }
    lastToken = token;
    token = scanToken();
  }

  if (lastToken.type == TOKEN_ERROR && lastToken.errorMessage != NULL) {
    if (strstr(lastToken.errorMessage, "Unterminated multiline string") !=
        NULL) {
      blockDepth++;
    }
  }

  int totalDepth = blockDepth + bracketDepth + braceDepth;
  return totalDepth < 0 ? 0 : totalDepth;
}

static void repl() {
  printf(COLOR_CYAN
         "================================================\n" COLOR_RESET);
  printf(COLOR_CYAN " 🌙 M.O.O.N. Interactive REPL v1.0\n" COLOR_RESET);
  printf(COLOR_DIM "    Type 'quit' or 'exit' to close it.\n" COLOR_RESET);
  printf(COLOR_CYAN
         "================================================\n\n" COLOR_RESET);

  isReplMode = true;
  linenoiseSetMultiLine(1);

  char source[8192] = ""; // The Multi-Line Accumulator Buffer
  int globalReplLine = 1;

  for (;;) {
    int currentDepth = calculateBlockDepth(source);
    char prompt[256];

    // 1. The Dynamic Prompt!
    if (currentDepth == 0) {
      snprintf(prompt, sizeof(prompt), "\x1b[36m moon\x1b[2m > \x1b[0m");
    } else {
      // The CLI Tree Engine!
      int offset = snprintf(prompt, sizeof(prompt), "\x1b[2m      ");
      for (int i = 0; i < currentDepth - 1; i++) {
        offset += snprintf(prompt + offset, sizeof(prompt) - offset, "│   ");
      }
      snprintf(prompt + offset, sizeof(prompt) - offset, "├─> \x1b[0m");
    }

    // 2. Grab the input
    char *line = linenoise(prompt);

    if (line == NULL) {
      if (errno == EAGAIN) {
        printf("\n");
        source[0] = '\0';
        continue;
      } else {
        printf(COLOR_DIM "\nShutting down orbital terminal...\n" COLOR_RESET);
        break;
      }
    }

    // 3. Clean Exits (Only allow quit if we aren't in the middle of a block)
    if (currentDepth == 0 &&
        (strncmp(line, "quit", 4) == 0 || strncmp(line, "exit", 4) == 0)) {
      printf(COLOR_DIM "Shutting down orbital terminal...\n" COLOR_RESET);
      free(line);
      break;
    }

    // 4. Append the new line to our accumulator
    if (strlen(source) + strlen(line) + 1 < sizeof(source)) {
      strcat(source, line);
      strcat(source,
             "\n"); // linenoise strips the newline, so we must add it back!
    } else {
      printf(COLOR_RED "Input buffer overflow! Resetting..." COLOR_RESET "\n");
      source[0] = '\0';
      free(line);
      continue;
    }

    // 5. Check if the block is finally closed!
    if (calculateBlockDepth(source) == 0) {

      // Empty Line Shield (Don't compile pure whitespace)
      bool isEmpty = true;
      for (int i = 0; source[i] != '\0'; i++) {
        if (source[i] != ' ' && source[i] != '\t' && source[i] != '\n' &&
            source[i] != '\r') {
          isEmpty = false;
          break;
        }
      }

      if (!isEmpty) {
        // Trim trailing newline from source before adding to history
        char historyCopy[8192];
        strncpy(historyCopy, source, sizeof(historyCopy));
        historyCopy[sizeof(historyCopy) - 1] = '\0';
        int len = strlen(historyCopy);
        if (len > 0 && historyCopy[len - 1] == '\n')
          historyCopy[len - 1] = '\0';
        linenoiseHistoryAdd(historyCopy);

        interpret(source, globalReplLine); // Execute the whole chunk at once!

        // Advance the global line tracker for the next REPL input
        for (int i = 0; source[i] != '\0'; i++) {
          if (source[i] == '\n') {
            globalReplLine++;
          }
        }
      }

      // Reset the accumulator for the next command
      source[0] = '\0';
    }
    free(line);
  }
}

char *readFile(const char *path) {
  FILE *file = fopen(path, "rb");
  if (file == NULL) {
    fprintf(stderr, "Could not open file \"%s\".\n", path);
    exit(74);
  }

  fseek(file, 0L, SEEK_END);
  size_t fileSize = ftell(file);
  rewind(file);

  char *buffer = malloc(fileSize + 1);
  if (buffer == NULL) {
    fprintf(stderr, "Not enough memory to read \"%s\".\n", path);
    exit(74);
  }

  size_t bytesRead = fread(buffer, sizeof(char), fileSize, file);
  if (bytesRead < fileSize) {
    fprintf(stderr, "Could not read file \"%s\".\n", path);
    exit(74);
  }

  buffer[bytesRead] = '\0';

  fclose(file);
  return buffer;
}

static void runFile(const char *path) {
  char *source = readFile(path);

  InterpretResult result = interpret(source, 1);
  free(source);

  if (result == INTERPRET_COMPILE_ERROR)
    exit(65);
  if (result == INTERPRET_RUNTIME_ERROR)
    exit(70);
}

#ifndef __EMSCRIPTEN__
int main(int argc, const char *argv[]) {
  const char *filePath = NULL;
  const char *inlineCode = NULL;
  bool runLsp = false;

  // --- ENGINE BOOTSTRAP ---
  initVM();
  // ------------------------

  bool hasInspectionFlag = false;
  bool runRequested = false;

  // --- COMMAND LINE FLAGS ---
  for (int i = 1; i < argc; i++) {
    if (strcmp(argv[i], "--vm") == 0) {
      vm.debugMode = true;
    } else if (strcmp(argv[i], "--ast") == 0) {
      printAstFlag = true;
      hasInspectionFlag = true;
    } else if (strcmp(argv[i], "--scan") == 0) {
      printScanFlag = true;
      hasInspectionFlag = true;
    } else if (strcmp(argv[i], "--bytecode") == 0) {
      printBytecodeFlag = true;
      hasInspectionFlag = true;
    } else if (strcmp(argv[i], "--sigtrie") == 0) {
      printSigTrieFlag = true;
      hasInspectionFlag = true;
    } else if (strcmp(argv[i], "-r") == 0 || strcmp(argv[i], "--run") == 0) {
      runRequested = true;
    } else if (strcmp(argv[i], "--no-run") == 0) {
      noRunFlag = true;
    } else if (strcmp(argv[i], "--lsp") == 0) {
      runLsp = true;
      isLspMode = true; // Tell the Error Engine to stay quiet!
    } else if (strcmp(argv[i], "-e") == 0) {
      if (i + 1 < argc) {
        inlineCode = argv[++i];
        runRequested = true;
      } else {
        fprintf(stderr, "Option -e requires an argument.\n");
        exit(64);
      }
    } else if (argv[i][0] == '-') {
      fprintf(stderr, "Unknown flag: %s\n", argv[i]);
      fprintf(stderr,
              "Usage: moon [--vm] [--ast] [--scan] [--bytecode] "
              "[--sigtrie] [-r | --run] [--no-run] [--lsp] [-e code] [path]\n");
      exit(64);
    } else {
      if (filePath != NULL) {
        fprintf(stderr, "Error: Multiple file paths provided.\n");
        exit(64);
      }
      filePath = argv[i];
    }
  }

  if (inlineCode != NULL && filePath != NULL) {
    fprintf(stderr,
            "Error: Cannot provide both a file path and -e inline code.\n");
    exit(64);
  }

  if (hasInspectionFlag && !runRequested) {
    noRunFlag = true;
  }

  // --- EXECUTION ROUTING ---
  // 2. Add the LSP branch
  if (runLsp) {
    if (!isCoreBootstrapped) {
      bootstrapCore();
      isCoreBootstrapped = true;
    }
    startLanguageServer();
  } else if (inlineCode != NULL) {
    InterpretResult result = interpret(inlineCode, 1);
    if (result == INTERPRET_COMPILE_ERROR)
      exit(65);
    if (result == INTERPRET_RUNTIME_ERROR)
      exit(70);
  } else if (filePath == NULL) {
    repl();
  } else {
    runFile(filePath);
  }

  freeVM();
  return 0;
}
#endif

#ifdef __EMSCRIPTEN__
#include <emscripten.h>

EMSCRIPTEN_KEEPALIVE
void initMoonWeb() {
  initVM();
  if (!isCoreBootstrapped) {
    bootstrapCore();
    isCoreBootstrapped = true;
  }
}

EMSCRIPTEN_KEEPALIVE
void executeMoonCode(const char *code) {
  freeVM();
  initMoonWeb();
  interpret(code, 1);
}

EMSCRIPTEN_KEEPALIVE
void setCompilerFlags(bool ast, bool scan, bool bytecode, bool sigtrie) {
  extern bool printAstFlag;
  extern bool printScanFlag;
  extern bool printBytecodeFlag;
  extern bool printSigTrieFlag;
  printAstFlag = ast;
  printScanFlag = scan;
  printBytecodeFlag = bytecode;
  printSigTrieFlag = sigtrie;
}
#endif

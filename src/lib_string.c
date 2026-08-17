#include <ctype.h>
#include <string.h>

#include "lib_string.h"
#include "memory.h"
#include "object.h"
#include "value.h"
#include "vm.h"

// --- THE PRIMITIVES ---

static Value upperNative(int argCount, Value *args) {
  if (argCount != 1)
    return NIL_VAL; // Arity Shield
  if (!IS_STRING(args[0]))
    return NIL_VAL; // Type Shield

  ObjString *str = AS_STRING(args[0]);
  flattenString(str);
  char *heapChars = ALLOCATE(char, str->length + 1);

  for (int i = 0; i < str->length; i++) {
    heapChars[i] = toupper(str->chars[i]);
  }
  heapChars[str->length] = '\0';

  return OBJ_VAL(takeString(heapChars, str->length));
}

static Value lowerNative(int argCount, Value *args) {
  if (argCount != 1)
    return NIL_VAL;
  if (!IS_STRING(args[0]))
    return NIL_VAL;

  ObjString *str = AS_STRING(args[0]);
  flattenString(str);
  char *heapChars = ALLOCATE(char, str->length + 1);

  for (int i = 0; i < str->length; i++) {
    heapChars[i] = tolower(str->chars[i]);
  }
  heapChars[str->length] = '\0';

  return OBJ_VAL(takeString(heapChars, str->length));
}

static Value trimNative(int argCount, Value *args) {
  if (argCount != 1)
    return NIL_VAL;
  if (!IS_STRING(args[0]))
    return NIL_VAL;

  ObjString *str = AS_STRING(args[0]);
  flattenString(str);
  if (str->length == 0)
    return args[0]; // Empty string

  int start = 0;
  while (start < str->length && isspace(str->chars[start])) {
    start++;
  }

  int end = str->length - 1;
  while (end > start && isspace(str->chars[end])) {
    end--;
  }

  int newLength = end - start + 1;
  return OBJ_VAL(copyString(str->chars + start, newLength));
}

static Value splitNative(int argCount, Value *args) {
  if (argCount != 2)
    return NIL_VAL;
  if (!IS_STRING(args[0]) || !IS_STRING(args[1]))
    return NIL_VAL;

  ObjString *string = AS_STRING(args[0]);
  ObjString *delim = AS_STRING(args[1]);
  flattenString(string);
  flattenString(delim);

  ObjList *list = newList();
  push(OBJ_VAL(list)); // GC Protection!

  if (delim->length == 0) {
    // --- THE UTF-8 EMOJI FIX ---
    // Split by actual Unicode character boundaries, not just bytes!
    int i = 0;
    while (i < string->length) {
      int charLen = 1;
      unsigned char c = string->chars[i];
      if ((c & 0xE0) == 0xC0)
        charLen = 2;
      else if ((c & 0xF0) == 0xE0)
        charLen = 3;
      else if ((c & 0xF8) == 0xF0)
        charLen = 4;

      // Prevent buffer overreads on malformed UTF-8
      if (i + charLen > string->length)
        charLen = string->length - i;

      ObjString *charStr = copyString(string->chars + i, charLen);
      push(OBJ_VAL(charStr)); // GC Protection
      appendList(list, OBJ_VAL(charStr));
      pop();
      i += charLen;
    }
  } else {
    // Split by delimiter
    char *start = string->chars;
    char *end;
    while ((end = strstr(start, delim->chars)) != NULL) {
      ObjString *chunk = copyString(start, end - start);
      push(OBJ_VAL(chunk)); // GC Protection
      appendList(list, OBJ_VAL(chunk));
      pop();
      start = end + delim->length;
    }
    // Add the remaining tail
    ObjString *finalChunk = copyString(start, strlen(start));
    push(OBJ_VAL(finalChunk)); // GC Protection
    appendList(list, OBJ_VAL(finalChunk));
    pop();
  }

  pop(); // Remove list from VM stack
  return OBJ_VAL(list);
}

static Value lengthStringNative(int argCount, Value *args) {
  if (argCount != 1) return NIL_VAL;
  if (!IS_STRING(args[0])) return NIL_VAL;

  ObjString *str = AS_STRING(args[0]);
  flattenString(str);
  
  // Return character count (UTF-8 aware) instead of just byte length
  int charCount = 0;
  int i = 0;
  while (i < str->length) {
    int charLen = 1;
    unsigned char c = str->chars[i];
    if ((c & 0xE0) == 0xC0) charLen = 2;
    else if ((c & 0xF0) == 0xE0) charLen = 3;
    else if ((c & 0xF8) == 0xF0) charLen = 4;
    
    if (i + charLen > str->length) charLen = str->length - i;
    i += charLen;
    charCount++;
  }
  
  return NUMBER_VAL((double)charCount);
}

static Value reverseStringNative(int argCount, Value *args) {
  if (argCount != 1) return NIL_VAL;
  if (!IS_STRING(args[0])) return NIL_VAL;

  ObjString *str = AS_STRING(args[0]);
  flattenString(str);

  char *heapChars = ALLOCATE(char, str->length + 1);
  int i = 0;
  int destCursor = str->length;

  while (i < str->length) {
    int charLen = 1;
    unsigned char c = str->chars[i];
    if ((c & 0xE0) == 0xC0) charLen = 2;
    else if ((c & 0xF0) == 0xE0) charLen = 3;
    else if ((c & 0xF8) == 0xF0) charLen = 4;

    if (i + charLen > str->length) charLen = str->length - i;

    destCursor -= charLen;
    memcpy(heapChars + destCursor, str->chars + i, charLen);
    i += charLen;
  }

  heapChars[str->length] = '\0';
  return OBJ_VAL(takeString(heapChars, str->length));
}

// --- THE HANDSHAKE ---

void registerStringLibrary() {
  REGISTER_PHRASE(NULL, "uppercase", "$1", 1, "uppercase$1", upperNative, vm.stringType);
  REGISTER_PHRASE(NULL, "lowercase", "$1", 1, "lowercase$1", lowerNative, vm.stringType);
  REGISTER_PHRASE(NULL, "trim", "$1", 1, "trim$1", trimNative, vm.stringType);
  REGISTER_PHRASE(NULL, "split", "$1,by,$1", 2, "split$1by$1", splitNative, vm.stringType, vm.stringType);
  REGISTER_PHRASE(NULL, "length", "of,$1", 1, "length#of$1", lengthStringNative, vm.stringType);
  REGISTER_PHRASE(NULL, "reverse", "$1", 1, "reverse$1", reverseStringNative, vm.stringType);
}

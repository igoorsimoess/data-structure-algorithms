#include "Booleano.h"

#define MaxStack 20

// define a struct with an int
typedef struct {
  // cursor of position where next element should be added to
  int top;
  void *table[MaxStack];
} Stack;

// Stack operations:
// create empty, check empty, check Full, Push and Pop

void createEmptyStack(Stack *);
void *peakTop(Stack *);
bool isStackEmpty(Stack *);
bool isStackFull(Stack *);
void pushStack(Stack *, void *);
void popStack(Stack *);

// -------------- implementation ---------------

void createEmptyStack(Stack *a) { a->top = 0; }

void *peakTop(Stack *a) {
  int k;
  void *t;

  if (a->top != 0) {
    k = a->top - 1;
    t = a->table[k];
  } else
    t = NULL;
  return t;
}

bool isStackEmpty(Stack *a) {
  int empty;

  if (a->top == 0)
    empty = TRUE;
  else
    empty = FALSE;
}

bool isStackFull(Stack *a) {
  int full;

  if (a->top == MaxStack)
    full = TRUE;
  else
    full = FALSE;
}

void pushStack(Stack *a, void *elem) {

  int k;
  k = a->top;
  if (a->top < MaxStack) {
    a->table[k] = elem;
    a->top = k + 1;
  }
}

void popStack{Stack * a} {
  int k;
  k = a->top;

  if (a->top != 0)
    a->top = k - 1;
}

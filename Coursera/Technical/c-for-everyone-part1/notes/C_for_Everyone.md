**C for Everyone, Part 1: Programming Fundamentals**

**MODULE 1**

**1.** **History of the C Programming Language**

- C language was invented by Dennis Ritchie in 1972.

- The main purpose of C was to write an operating system.

- The operating system created was Unix, which became very famous.

- Unix was developed at Bell Labs by Dennis Ritchie and Ken Thompson.

- Unix was released as a free product for people to use.

- Unix was designed for small timesharing systems allowing multi-user
  access.

- It was important during the era of minicomputers, which were smaller
  and cheaper than large IBM or Burroughs computers.

- Unix influenced many systems, including Linux and the Macintosh
  Operating System.

- Dennis Ritchie and Ken Thompson won the Turing Award for their work.

- Key Terms:

  - C Programming Language: A language invented to write operating
    systems.

  - Unix: An operating system written in C, known for multi-user
    capabilities.

  - Timesharing System: A system that allows multiple users to use a
    computer at the same time.

  - Minicomputer: Smaller, less expensive computers compared to large
    mainframes.

**2.** **Tools Needed to Learn C Programming**

- To learn C programming, you need two basic tools: a C compiler and a
  plain text editor.

- Avoid using editors like Microsoft Word because they add special
  characters that confuse the compiler.

- On Windows, you can use Notepad as a simple editor and the GNU
  Compiler Collection (GCC) as a free C compiler.

- Visual Studio is a good option for Windows users as a C programming
  environment.

- The instructor uses the VI (or VIM) editor on a Mac with the Terminal
  window, which is a simple Unix-based environment.

- Write your code first on paper to think through the logic and check
  syntax before typing it in the editor.

- Save C source files with a ".c" extension, for example, sample.c.

- Compile code using GCC; the default output executable is "a.out" but
  you can specify a name like "sample.exe" using the "-o" option.

- Key Terms:

  - Compiler: A program that translates C code into machine code.
    Example: GCC.

  - Editor: A program to write and edit code. Example: VI or Notepad.

  - Source code file: A text file containing C code, saved with ".c"
    extension. Example: sample.c

  - Executable: The machine code file created after compiling. Example:
    a.out or sample.exe

Demo Main Steps:

1.  Write code on paper first.

2.  Open editor (VI) and create a file named sample.c.

3.  Write the C code in the editor.

4.  Save and exit the editor.

5.  Compile the code using GCC: gcc sample.c

6.  Fix any syntax errors by editing and recompiling.

7.  Run the executable file (default a.out or specified name).

8.  Observe the program output.

![image](media/image1.png)

**3.** **Developing and Debugging a C Program in Unix Terminal**

- The instructor works in a Unix terminal on a Mac, showing files in a
  directory with the ls command.

- Executable files like add2.exe can be run by typing their name;
  example: add2.exe asks for two floats and sums them.

- To modify a program (e.g., change from adding two floats to three),
  create a new file add3.c using the vi editor.

- Editing involves commands like cw (change word) and inserting text;
  the instructor intentionally makes syntax errors to show debugging.

- Compilation is done with gcc -o add3.exe add3.c; errors and warnings
  appear if code has mistakes.

- Fixing errors involves re-editing the file, recompiling, and testing
  until no errors or warnings remain.

- Running add3.exe after fixing shows correct input/output for three
  floats.

- The instructor notes different environments (Windows, IDEs) but
  focuses on Unix terminal workflow.

Key Terms:

- Unix terminal: Command-line interface for interacting with the
  computer.

- ls: Command to list files in the current directory.

- Executable (.exe): A compiled program ready to run.

- vi: A text editor used in Unix systems.

- Compile: Convert source code (.c) into executable code.

- Syntax error: Mistake in code that prevents compiling.

- Warning: A message about potential issues that may not stop
  compilation.

Demo Main Steps:

1.  List files with ls.

2.  Run existing program: add2.exe.

3.  Create new file: vi add3.c.

4.  Edit code to change from two floats to three floats.

5.  Introduce intentional errors.

6.  Compile with gcc -o add3.exe add3.c.

7.  Observe errors/warnings.

8.  Re-edit to fix errors.

9.  Recompile until no errors.

10. Run program and test input/output.

![image](media/image2.png)

![image](media/image3.png)

**4. First program**

- Dennis Ritchie created the C programming language in 1972 at Bell
  Labs.

- He worked with Ken Thompson, who co-created the Unix operating system.

- Unix-operating system built using C.

- C is small, low-level, and highly efficient.

- C was originally made to build the Unix operating system.

- C is sometimes called a portable assembler because it translates
  easily to machine code.

- Portable assembler - C can be translated easily to machine code on
  different machines.

- C replaced older languages like B and BCPL, which were influenced by
  Algol 60.

- The book "The C Programming Language" by Kernighan and Ritchie is the
  original C language guide.

- Important C syntax includes keywords like int, main function, braces
  {}, semicolons ;, and escape sequences like \n for new line.

- Semicolon ; - ends a statement in C.

- Braces {} - group code blocks.

- Algol 60 - early programming language influencing C.

DEMO STEPS:

1.  Write the C program with \#include \<stdio.h\> to use input-output
    functions.

2.  ![image](media/image4.png)Define main function with
    int main() and open brace {.

3.  Use printf("hello world\n"); to print text and move to a new line.

4.  Use return 0; to end the program and signal success.

5.  Close main function with }.

![image](media/image5.png)

**5.** **Program with Input and Output - Area of a Circle**

- Program calculates area of a circle using radius input from user.

- Uses standard input/output functions: printf for output, scanf for
  input.

- printf - function to print output on screen. Example: printf("Enter
  radius");

- scanf - function to read input from keyboard. Example: scanf("%lf",
  &radius);

- Pi is defined as 3.14159 using a preprocessor directive (#define).

- \#define - preprocessor directive to define constants. Example:
  \#define Pi 3.14159

- Variables area and radius are declared as double and initialized to
  0.0.

- Program prompts user to enter radius.

- scanf reads radius value from keyboard using & operator.

- Area is calculated as Pi times radius squared.

- Result is printed with printf using %lf format for double.

![image](media/image6.png)DEMO STEPS:

1\. Declare variables area and radius as double, initialize to 0.0.

2\. Print prompt "Please enter a radius."

3\. Use scanf to read radius value from user input.

4\. Calculate area = Pi *radius* radius.

![image](media/image7.png)5. Print the area result.

6\. Return 0 to end program.

**6.** **Distance Marathon in Kilometers**

- Output is very important in programming; programs must produce
  answers.

- Comments in code are ignored by the computer but help humans
  understand the program.

- \#include \<stdio.h\> is a pre-processor command to include code for
  input/output functions like printf.

- main() is the starting point of the program; int means it returns an
  integer.

- Variables miles and yards are integers; kilometers is a double for
  decimal values.

- Use 1760.0 (double) instead of 1760 (int) to avoid integer division
  errors.

- printf uses format specifiers like %lf to print double values.

- return 0 means the program ended successfully.

- Output is very important in programming; programs must produce
  answers.

- Comments in code are ignored by the computer but help humans
  understand the program.

- \#include \<stdio.h\> is a pre-processor command to include code for
  input/output functions like printf.

- main() is the starting point of the program; int means it returns an
  integer.

- Variables miles and yards are integers; kilometers is a double for
  decimal values.

- Use 1760.0 (double) instead of 1760 (int) to avoid integer division
  errors.

- printf uses format specifiers like %lf to print double values.

- return 0 means the program ended successfully.

DEMO STEPS:

1\. Declare and initialize miles and yards as integers.

2\. Declare kilometers as double.

3\. Calculate kilometers using formula: kilometers = 1.609 \* miles +
yards / 1760.0

4\. Print the result using printf with format specifier %lf.

![image](media/image8.png)5.
Return 0 to end the program.

![image](media/image9.png)

**MODULE 2**

**1.Simple input/output: Sum of two floating point numbers**

- Program prints sum of two floating point numbers.

- Uses scanf to read input values.

- Uses printf to display result.

- C program made of characters grouped into tokens.

- Tokens include comments, preprocessor directives, identifiers,
  operators, punctuation.

- Comments start with / *and end with* /; missing end causes error.

- Preprocessor directives start with \#, like \#include for libraries.

- Identifiers are names like a, b, main.

- Operators like +, &, && have different meanings depending on context.

- Punctuation like braces {} and semicolon ; are important for syntax.

- Compiler checks syntax and shows errors if code is wrong.

- Semantic correctness means program works as intended after fixing
  syntax.

KEY TERMS:

- Token - smallest unit in C code. Example: int, main, +, ;

- Comment - ignored text between / *and* /. Example: / *this is a
  comment* /

- Preprocessor directive - line starting with \#. Example: \#include
  \<stdio.h\>

- Identifier - name for variables or functions. Example: main, a, b

- Operator - symbol for operations. Example: + means add

- Punctuation - symbols like { } ; that structure code

DEMO STEPS:

1\. Write program with tokens: identifiers, operators, punctuation.

2\. Compile program to check syntax correctness.

3\. Fix any syntax errors shown by compiler.

4\. Run program to check semantic correctness (correct output).

![image](media/image10.png)![image](media/image11.png)

**2.** **Comments in C Programming**

- Comments are important for documenting and making code readable.

- In C, comments can be multiline using /\* *and \** /.

- Anything inside /\* *and \**/ is ignored by the compiler.

- Comments help maintain and modify programs easily.

- Another style is single-line comments using //.

- Single-line comments ignore everything after // on that line.

- Modern compilers support // comments, older ones may not.

- Example: area in kilometers commented with /\* *... \**/ and //.

KEY TERMS:

- Comment - text ignored by compiler, used for notes. Example: /\* *This
  is a comment \**/

- Multiline comment - comment spanning multiple lines using /\* *and \**
  /.

- Single-line comment - comment for one line using //.

DEMO STEPS:

1\. Open circle.c file and look at existing multiline comment. State:
Code has /\* *comment \**/ around notes.

2\. Add a new comment for area in kilometers using /\* *... \**/. State:
Comment added inside /\* *and \**/.

3\. Add a single-line comment using // for rest of line comment. State:
Comment added after // on one line.

4\. Compile the program to check if comments cause errors. State:
Compilation successful, no errors.

5\. Run the program, enter radius 2. State: Program outputs area 12.566
square meters.

**3.** **Keywords in C Language**

- Keywords are special tokens in C that cannot be used as normal names.

- Main is not a keyword; it is an identifier for the program's starting
  function.

- Preprocessor words like include and define are not keywords.

- Keywords include data types like int, char, double, float, long, and
  enum.

- Control flow keywords include break, continue, goto, for, if, else,
  return.

- Goto is considered obsolete and should be avoided.

- Storage class keywords include auto (obsolete), register (obsolete),
  and static.

- C has about 30 keywords; C++ has many more, about 96.

KEY TERMS:

- Keyword - reserved word in C that has special meaning. Example: int,
  if, return.

- Identifier - name used for variables or functions. Example: main.

- Preprocessor directive - special commands starting with \#. Example:
  \#include.

- Data types - define variable types. Example: int for integers, char
  for characters.

- Control flow - keywords that control program execution. Example: if,
  else, for.

- Storage class - keywords that define variable storage. Example:
  static.

The main categories of keywords in C programming are:

- Data Types: Keywords that define variable types, such as int, char,
  float, double, long, and enum.

- Control Flow: Keywords that control the execution flow of the program,
  like if, else, for, break, continue, goto, and return.

- Storage Class: Keywords that specify variable storage and lifetime,
  including auto (obsolete), register (obsolete), and static.

- Others: Keywords like typedef (for creating new type names), struct
  (for defining structures), and union (special data type, less commonly
  used).

DEMO STEPS:

1\. Look at the list of keywords in ANSI C.

2\. Group keywords by function: data types, control flow, storage class.

3\. Note obsolete keywords like auto and register.

4\. Compare keyword count in C and C++.

**4.** **Identifiers in C Programming**

- Identifiers are names used in code for variables, functions, etc.

- Keywords like int are not identifiers.

- Identifiers start with a letter or underscore, followed by letters,
  digits, or underscores.

- Identifiers can be long but usually are 10-12 characters max.

- Underscores separate words in multi-word identifiers (e.g.,
  two_words).

- Capital letters can also separate words (e.g., twoWords).

- Digits cannot be the first character in an identifier.

- Good identifiers help document and make code readable.

- Examples of good identifiers: main, printf, radius, area, i, j, k, n.

- Bad identifiers: starting with digits, using special characters like
  \# or -.

- Constants often use all capital letters (e.g., PI).

- Context matters for choosing good identifiers.

KEY TERMS:

- Identifier - name for variables, functions, etc. Example: main,
  radius.

- Keyword - reserved word in C, not an identifier. Example: int, double.

- Underscore - character used to separate words in identifiers. Example:
  two_words.

- Constant - fixed value, often named in all caps. Example: PI.

- Syntax equation - rule for forming identifiers: letter or underscore
  first, then letters, digits, or underscores.

The rules for forming valid identifiers in C are:

- The first character must be a letter (A-Z or a-z) or an underscore
  (\_).

- After the first character, you can use letters, digits (0-9), or
  underscores.

- Identifiers cannot start with a digit.

- Identifiers cannot contain special characters like \#, -, or spaces.

- Identifiers can be as long as you want, but usually are kept to about
  10-12 characters for readability.

6.  **Operator Precedence in C**

> Operator precedence in C programming is the set of rules that
> determines the order in which different operators in an expression are
> evaluated.

- Operator precedence decides the order C evaluates expressions.

- Example: a = 4 + b *2; multiplication (*) happens before addition (+).

- Associativity tells if operators group left-to-right or right-to-left.

- Primary expression operators include post-increment (a++),
  post-decrement (a--), indexing, and function calls.

- Unary operators like unary plus (+), unary minus (-), dereferencing
  (\*), and address-of (&) have higher precedence than binary operators.

- Arithmetic operators: multiplication (\*), division (/), modulo (%)
  have higher precedence than addition (+) and subtraction (-).

- Bitwise and logical operators have different precedence and meanings.

- Assignment operators (=, +=, -=, etc.) have lower precedence.

- Comma operator (,) has the lowest precedence and evaluates expressions
  left to right.

KEY TERMS:

- Operator precedence - order in which operators are evaluated. Example:
  \* before +.

- Associativity - direction operators group. Example: left-to-right
  for + and -.

- Unary operator - operator with one operand. Example: unary minus (-a).

- Binary operator - operator with two operands. Example: a + b.

- Comma operator - evaluates expressions in sequence. Example: (a=1,
  b=2).

DEMO STEPS:

1\. Expression: 3 *5 = 15 (simple multiplication)*

*2. Expression: 3* 5 + 2 = 17 (multiplication first, then addition)

3\. Expression: 3 \* (5 + 2) = 21 (parentheses change order, add first)

4\. Expression: 3 / 5 (integer division) = 0 (because both are integers)

5\. Expression: 3.0 / 5 (floating division) = 0.6 (because 3.0 is
double)

**7.** **Expression Evaluation in C**

In C programming, expression evaluation is like following a recipe
step-by-step to get the final dish. Expressions combine variables and
operators (like plus +, minus -, or multiply \*) to calculate values.
But just like in cooking, the order in which you add ingredients
matters! In C, operators have a "precedence" which tells you which
operation to do first, and "associativity" which tells you the direction
to evaluate when operators have the same precedence.

Imagine you have three numbers: a = 1, b = 2, and c. If you write c =
a + b;, C first adds a and b (because + has higher precedence than =),
then assigns the result to c. Parentheses ( ) are like putting a note on
the recipe to say "do this part first," so if you write c = (a + b); it
makes the order very clear. Also, most operators like + and - are
evaluated left to right (left associativity), but assignment (=) goes
right to left (right associativity), meaning in a = b = c = 3; C assigns
3 to c, then c to b, then b to a.

**8.** **More Complicated Expression Evaluation**

- Slash (/) can mean divide or start of comment, depends on context.

- Divide can be integer divide or floating point divide.

- Modulo (%) gives remainder of integer division.

- C language has unique operators: ++ (auto-increment), --
  (auto-decrement).

- Assignment operators include +=, -=, but == is a logical operator.

- Use parentheses to control order of operations.

- Integer divide drops remainder (3/7 = 0), floating divide keeps
  decimal (5/2.0 = 2.5).

- Pre-increment (++b) increments before assignment; post-increment (b++)
  assigns then increments.

![image](media/image12.png)

![image](media/image13.png)

**9. Declarations**

1\. Programs have declarations, assignment operator, expressions, and
types. 2. Types shown: int (whole numbers) and double (floating-point
numbers). 3. Simple declaration: type + identifier + semicolon (e.g.,
int a;). 4. Declaration with initialization uses = (e.g., int a = 2;).
5. Multiple declarations can be comma-separated (e.g., int a = 3, b =
5;). 6. Example declares int a=5, b=7, c=6 and double average=0.0. 7.
Average calculated as (a + b + c) / 3.0 to get a double result. 8.
Printf used to show variable values and average.

Key Terms:

- Declaration: Define a variable with a type and name. Example: int a;

- Initialization: Assign a value when declaring. Example: int a = 2;

- Assignment: Change a variable’s value after declaration. Example: a =
  5;

- int: Integer type for whole numbers. Example: int a = 5;

- double: Floating-point type for decimals. Example: double average =
  0.0;

- Expression: Combination of variables and values. Example: a + b + c;

- Conversion: Changing type during calculation or assignment. Example:
  dividing by 3.0 converts int sum to double.

**10. The char type (File included in Downloads)**

In programming, especially in C, the type "char" represents a single
character, like a letter, digit, or symbol.

- Char is a fundamental data type for text processing.

- A char is a single character in single quotes, like 'a' or '7'.

- Char values correspond to ASCII integer codes (0-127).

- Uppercase letters A-Z have ASCII codes 65-90.

- Lowercase letters a-z have ASCII codes 97-122.

- Digits '0'-'9' have ASCII codes 48-57.

- Non-printing chars like \n (newline) and \a (bell) have special
  actions.

- Char values can be stored in a byte (8 bits).

- Printing chars as %d shows their ASCII integer value.

- Adding 1 or 2 to a char moves to next ASCII chars.

KEY TERMS:

- Char - a single character in single quotes. Example: 'a'

- ASCII - a table of 128 characters with integer codes. Example: 'A' =
  65

- Non-printing character - a char that triggers an action, not shown.
  Example: \n moves to new line

- %c - format specifier to print a char

- %d - format specifier to print an integer

**11. Data Types - int and Variations**

- In programming, an integer (often called int) is a basic type of data
  that represents whole numbers, numbers without fractions or decimals.

- Think of integers as the counting numbers you use every day, like 1,
  2, 3, or even negative numbers like -5 or -10.

- They are essential because many programs need to work with whole
  numbers, whether counting items, indexing lists, or performing
  calculations.

- Now, integers come in different variations to handle different sizes
  and types of numbers.

- Imagine you have boxes of different sizes to store your numbers: a
  small box (short), a regular box (int), and a big box (long).

- The short integer uses less space but can hold smaller numbers, the
  regular int holds medium-sized numbers, and the long integer can store
  very large numbers.

- There's also an unsigned integer, which is like a box that only holds
  positive numbers and zero, so it can store bigger positive numbers
  than a signed integer of the same size because it doesn't need to
  reserve space for negative numbers.

**MODULE 3**

**1.** **Logical Operators and Short-Circuit Evaluation**

- Logical operators - symbols that combine or modify true/false
  conditions. Example: && means AND, which is true only if both
  conditions are true.

- Expressions - statements that evaluate to true or false based on
  conditions. Example: outside && weather checks if both are true.

- Short-circuit evaluation - a way to stop checking conditions early if
  the result is already known. Example: if outside is false, the program
  does not check weather in an AND expression.

<!-- -->

- Program decides if you need an umbrella based on outside and weather.

- outside = 1 means outside, 0 means inside.

- weather = 1 means raining, 0 means not raining.

- Logical AND (&&) is true only if both outside and weather are true
  (1).

- If outside is false (0), no need to check weather because result is
  false.

- This skipping is called short-circuit evaluation.

- Logical AND has low precedence, evaluated after math expressions.

KEY TERMS:

- Logical AND (&&) - true if both parts are true. Example: outside &&
  weather.

- Short-circuit evaluation - stops checking if first part decides
  result. Example: if outside is 0, no need to check weather.

- Precedence - order of operations. Logical AND is lower than math.

**2. The conditional statement if and if-else**

- Programs can be non-linear, meaning they don't just run line by line.

- If-else statements let the program choose between two actions.

- Example program asks user for speed as an integer.

- If speed is less than 65, print "no speeding ticket".

- If speed is 65 or more, print "speeding ticket".

- Relational operators used: \<, \>, \<=, \>=.

- Arithmetic operators have higher precedence than relational operators.

- If statement can be used alone without else for simpler conditions.

KEY TERMS:

- if-else statement - chooses between two actions based on a condition.
  Example: if speed \< 65 then no ticket else ticket.

- relational operators - compare values. Example: \< means less than.

- precedence - order in which operations are done. Example: addition
  done before comparison.

- expression - a statement that evaluates to true (non-zero) or false
  (zero).

![image](media/image14.png)

**3.** **The for loop explained with example**

- for loop is like while loop but shorter and easier to write.

- It has three parts inside parentheses: initializer, test condition,
  increment/decrement.

- Example: for (i = 1; i \<= 5; i++) prints "count i sheep" from 1 to 5.

- i++: increase i by 1 each time the loop runs.

- The loop starts with i = 1, checks if i \<= 5, runs the print, then
  adds 1 to i.

- The loop stops when i becomes 6 because test fails.

- General syntax: for (e1; e2; e3) statement, where e1 is start, e2 is
  test, e3 is increment/decrement.

- for loop can replace while loop by combining init, test, and increment
  in one line.

- Example with sum: sum numbers from 1 to 4 using for loop and print
  result after loop.

KEY TERMS:

- for loop - a loop with start, test, and increment in one line.
  Example: for (i=1; i\<=5; i++)

- initializer (e1) - sets starting value. Example: i = 1

- terminating condition (e2) - test to stop loop. Example: i \<= 5

- increment (e3) - changes variable each loop. Example: i++

![image](media/image15.png)![image](media/image16.png)

**MODULE 4**

**1.** **Functions in C**

- Functions are like paragraphs in coding; they group statements to do
  one task.

- We have used functions before like main(), printf(), scanf(), and
  rand().

- Functions help reuse code and make big programs manageable.

- Good functions do one thing well and are usually short (about one page
  of code).

- Functions have a return type, a name, parameters, and a body with
  code.

- Example function: void write_address(void) prints two lines with
  printf.

- To use a function, call it by its name followed by parentheses and
  semicolon.

- Functions make code easier to test and understand.

KEY TERMS:

- Function - a block of code that does one task. Example: printf prints
  text.

- Return type - the type of value a function gives back. Example: void
  means no value.

- Parameter - input to a function. Example: printf takes a format string
  and values.

- Encapsulation - breaking code into smaller parts. Example: functions
  inside main.

- Block - code inside braces { } that belongs to a function.

**2.** **Return Statement in Functions**

- eturn statement controls flow in functions.

- Main function returns 0 to operating system, meaning normal exit.

- Syntax: return; or return expression;

- Examples: return; return 0; return (a + b);

- Functions return values matching their declared type.

- Example function cube returns cube of a double value.

- Implicit type conversion can happen in return.

- Calling cube(3) returns 27.0 as double, not int.

KEY TERMS:

- return statement - ends function and sends value back. Example: return
  0;

- main function - starting point of program, returns status to OS.

- expression - calculation or value returned. Example: a + b

- type conversion - changing data type automatically. Example: int 3 to
  double 3.0

**3.** **Recursive Countdown Example**

KEY POINTS:

- Recursion means a function calls itself.

- Useful for doing repeated tasks.

- Example: countdown from a number to zero.

- Iteration uses loops like while or for.

- Recursive version has a base case and a recursive case.

- Base case stops recursion (n = 0, print "blastoff").

- Recursive case prints current number and calls itself with n-1.

- Recursion is similar to mathematical induction.

To convert an iterative countdown to a recursive one:

1.  Identify the base case: when the countdown reaches zero, print
    "blastoff" and stop.

2.  For the recursive case, print the current number.

3.  Call the same countdown function again with the number decreased by
    one.

4.  The function keeps calling itself until it reaches the base case.

KEY TERMS:

- Recursion - function calls itself to repeat a task. Example: countdown
  function calls itself with smaller n.

- Base case - condition to stop recursion. Example: when n equals zero.

- Recursive case - part where function calls itself. Example: print n
  and call countdown(n-1).

- Iteration - repeating with loops like while or for. Example: while
  loop countdown.

**MODULE 5**

**1. Pointers and simple arrays**

- Array - a collection of elements of the same type stored in order.
  Example: int data\[100\]; means an array of 100 integers.

- Arrays start at index 0, so data\[0\] is the first element.

- Arrays store data in continuous memory locations.

- Use loops to process arrays easily, like summing all elements.

- Arrays and pointers are related but arrays are simpler to start with

- Index - position of an element in an array, starting at 0. Example:
  data\[0\] is first element.

- Pointer - a variable that stores memory address. Related to arrays but
  more advanced.

**2.** **Arrays and Strings in C**

- Arrays hold multiple variables indexed from 0.

- Initialize arrays with curly braces and comma-separated values.

- If you list one value, all elements get that value.

- You can omit array size; compiler counts initializer values.

- Strings are arrays of char ending with a sentinel zero character '\0'.

- String "ab" is stored as 'a', 'b', '\0'.

- Spaces in strings count as characters with ASCII value 32.

- Sentinel zero marks the end of a string for loops.

KEY TERMS:

- Array - a group of indexed variables. Example: int data\[5\] = {1, 2,
  3, 4, 5};

- Initialization - giving starting values to variables or arrays.

- Sentinel character - zero '\0' marking end of string.

- String - array of chars ending with sentinel zero.

- ASCII - numeric code for characters. Space = 32

**3.** **Pointers and simple arrays**

- An array is stored in memory starting at a base address.

- The array elements are stored contiguously in memory.

- Example: An integer array with 4 elements stored at addresses 7006,
  7010, 7014, 7018.

- Address calculation: base address + index \* size of element (in
  bytes).

- Pointer variables store addresses of other variables.

- Example: Pointer p stores the address of integer variable a.

- Dereferencing a pointer (\*p) gives the value stored at the address.

- Printing p shows the address; printing \*p shows the value at that
  address.

KEY TERMS:

- Array - a collection of elements stored contiguously in memory.
  Example: int data\[4\] = {2,4,6,8}

- Base address - the starting memory location of an array. Example: 7006

- Pointer - a variable that stores a memory address. Example: int \*p;

- Dereferencing - accessing the value at the address stored in a
  pointer. Example: \*p

- Address arithmetic - calculating the address of an element in an
  array. Example: base + index \* size

**4.** **Bubble Sort in C - Sorting Algorithm Explained**

- Bubble sort is a simple sorting algorithm, good for small arrays but
  inefficient for large ones.

- Sorting helps find data quickly, like looking up a phone number in a
  big city phone book.

- Sorted data allows searching in logarithmic time, much faster than
  searching unsorted data.

- Bubble sort works by repeatedly swapping out-of-order elements to
  "bubble" the largest to the right.

- The algorithm uses two loops: outer loop for passes, inner loop for
  comparing adjacent elements.

- Swap function uses pointers to exchange values by reference.

- Printing the array after each pass helps see how sorting progresses.

- Bubble sort can be improved by stopping early if no swaps happen in a
  pass.

KEY TERMS:

- Bubble Sort - simple sorting by swapping adjacent out-of-order
  elements.

- Swap - exchanging two values using pointers.

- Pointer Parameters - passing addresses to functions to modify original
  data.

- Logarithmic Time - searching time that grows slowly compared to data
  size.

- Double Loop - two nested loops, outer and inner, for sorting passes
  and comparisons.

![image](media/image17.png)

**5.Merge Sort Explanation and Algorithm**

- Merge sort uses divide-and-conquer strategy.

- It merges two sorted piles into one sorted pile.

- Example: pile A = 3, 5, 7; pile B = 1, 2, 4.

- Compare smallest elements of each pile, move smaller to result pile.

- Continue until one pile is empty, then add remaining elements.

- Merge sort runs in order n log n time, more efficient than bubble
  sort.

- Uses three indexes to track positions in piles A, B, and result pile
  C.

- Cleanup phase adds leftover elements from one pile after the other is
  empty.

KEY TERMS:

- Merge sort - sorting algorithm that merges sorted piles into one
  sorted list.

- Divide-and-conquer - breaking problem into smaller parts, solving
  each, then combining.

- Pile - a list or array of sorted elements.

- Cleanup phase - adding remaining elements after one pile is empty.

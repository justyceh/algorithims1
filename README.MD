# Github Repo for Analysis of Algorithims Lecture 1




### What is a algorithim?

```
A step by step procedure for solving a problem or accomplishing some end

A finite sequence of rigorous instructions, typically used to solve a class of specific problems or to perform a computation
```



### Algorithims and Computing steps

1. Problem definition 
Define the problem, and constraints, rules, etc

2. Development of a model
Model the problem, explain it

3. Specifiction of the algorithim
Find the best algorithm to solve the given problem

4. Design an algorithim
First do natural language, then psuedocode, flowcharts, then real code

5. Check the correctness of the algorithm 
Make sure it works for end cases and runs correctly

6. Analysis of algorithim 
Analyze time and space complexity of the algorithm

7. Implementation of algorithm
Build the algorithm in whatever language

8. Program testing

9. Documentation preparation


### Why study Algorithims?

- Necessary in any computer programming problem
    - Improve algorithm efficiency: run faster, process more data, do something that would be impossible

    - Scalability: solve problems of extremely large size

    - Technology improves things by a constant factor
- Compare algorithms

- Algorithm field study

- Learn techniques of algorithm design and analysis


### Applications

- Multimedia
    - CD player, DVD, MP3, JPG, DivX, HDTV

- Internet
    - Packeting routing
    - Data retrieval

- Communication
    - Cell phones, e commerce

- Computers
    - Circuit layout, file systems


### Data formats
- The format in which the data is coded so that it can be recognized, read, and used by programs and applications

- Text data types like strings, numbers, zoned decimals, calendars, and booleans

- Binary data types such as two's complement integers, BCD, packed decimals, floats, calendars and booleans

- Fixed length data and data delimited by text or binary markup

- Industry standards like CSV, swift, fix, hl6, x12, hipaa, edifact, iso8583

- Bit data of arbitray length

- Pattern languages for text, numbers, and calendars and others


### Different classes of problems

- Sorting

- Searching

- String processing

- Graph problems

- Geometric problems

- Numerical problems


### Different design paradigms

- Divide and conquer

- Incremental

- Dynamic programming

- Greedy algorithms

- Randomized / probalistic 

### Analyzing algorithms

- Predict amount of resources required
    - memory: how much space is needed, gb? bytes?

    - computational time: how fast does the algorithm run?

- FACT: run time grows with the size of the input

- Input size: number of elements in the input
    - Size of an array
    - polynomial degree
    - number of elements in a matrix
    - number of bits in the binary represnetation of the input 
    - Vertices and edges in a graph

- Running time: number of primitive operations (steps) executed before termination
    - Arithmetic operations like + - *, data movement, control, decision making, comparisons


### Algorithm efficiency vs speed
- Building efficient algorithms will save much more time in the end, take this example of sorting

Your friends computer = 10^9 instructions/second
Friends algorithm 2n^2 instructions

Your computer = 10^7 instructions/second (slower then your friends)
Your algorithm 50nlgn instructions (more efficient than your friends)

If we sort 10^6 numbers

Friens total time is 2*10^6^2 / 10^9 = 2000 seconds

Your total time is 50*10^6 * lg10^6 / 10^7 = 100 seconds

This giant gap in seconds is explained by the far better efficiency of the lgn algorithm


### Algorithm Analysis example

Alg: Min(a[1], ..., a[n])

m <- a[1]

for i <- 2 to n
    if a[i] < m
    m <- a[i]

This algorithm here is a minimum algorithm, it finds the smallest value by traversing through the list and for each number smaller than the number we have stored we update it

Run time:
- The number of primitive operations steps executed before termination

T(n) = 1 is the first step

+ (n) because of the for loop happening n times

+ (n-1) because of the if condition happening n - 1 times

+ (n-1) because of the assignment happening n - 1 times

Order (rate) of growth
- The leading term of the formula
- Expresses the asymptotic behavior of the algorithm


### Typical function run times

- 1 (constant run time)

- logN (logarithmic)

- n (linear)

- n log(n)

- n^2 (quadratic)

- n^3 (cubic)

- n^k (polynomial)

- 2^n exponential

### Asymptotic Notations

- A way to describe behavior of funcitons in the limit
- Abstracts away low order terms and constant factors
- How we indicate run times of algorithms
- Describes the running time of an algorithm as n grows to infinity

O Notation === asymptotic "less than and equal" f(n) <= g(n)
Omega Notation === asymptotic "greater than and equal" f(n) >= g(n)
Theta Notation === asymptotic "equality" f(n) = g(n)


### Examples
O Notation === Less than and equal

2n^2 vs n^3. Is 2n^2 less than and equal to n^3. Yes so 2n^2 = O(n^3)
n^2 vs n^2. Is n^2 less than and equal to n^2. Its equal so yes n^2 = O(n^2)
n^3 vs nlog(n). Is n^2 less than nlogn. Nope nlogn is less so n^2 != O(nlogn)

Ω
n^3 vs n^2. Is n^3 greater than or equal to n^2. Yes its greater so n^3 = Ω(n^2)
n vs logn. Is n greater than or equal to nlogn. Yes it is greater so n = Ω(nlogn)
n vs n^2. Is n greater than or equal to n^2. No it is less so n != Ω(n^2)
Θ
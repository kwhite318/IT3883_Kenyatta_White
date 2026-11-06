# IT3883_Kenyatta_White
  # Assignment 4 Network Communication- Sockets

## Description
This assignment is made up of two simple python programs that talk to each other over a TCP socket using python's socket library. 
Program A asks the user to type in a string and sends it to Program B.
Program B receives the string, converts it to all uppercase, and sends it back to Program A, which prints the result to the console.
Both programs use a hard coded IP address (127.0.0.1) and port number (45000).



## How to Run
1. Make sure Python 3 is installed.
2. Open 2 terminals in the folder containing 'programA.py' and 'programB.py'
3. In the first terminal, run 'python programB.py' (Program B has to be running first so it can listen for a connection)
4. In the second terminal, run 'python programA.py' and type in a string when prompted.

## Files
- 'programA.py' is the source code for Program A (sends the string and prints the response)
- 'programB.py' is the source code for Program B (receives string, converts, and sends it back)
- 'OutputProgramAB.jpg' is a screenshot of the programs' output

## Output

![program output](OutputProgramAB.jpg)

## Resources
1. Module slides (Netowrk programming)
2. GeeksforGeeks socket programming in python article
   https://www.geeksforgeeks.org/python/socket-programming-python/ 
4. YouTube video
   https://www.youtube.com/watch?v=9ph6UAIluzQ&vl=en

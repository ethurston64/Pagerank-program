# c4046249_csc1034_project3_2024
The purpose of this project is to estimate the PageRank of web pages using stochastic and distribution algorithms.

# Requirements
- Python

# Files
- `page_rank.py`: Main script to run the PageRank algorithms.
- `progress.py`: Handles progress bar during execution.
- `school_web2024-1.txt`: Input file containing the graph data.
- `README.md`: Documentation for the project.
- `LICENSE.md`: Licensing for the project.

# How to run the project
To run this project, structure your commands like this:
python page_rank.py <datafile> -m <method> [-r <repeats>] [-s <steps>] [-n <number>]

-r <repeats> is for the stochastic algorithm

# Algorithms
Stochastic pagerank starts from a random page, moves to a randomly selected linked page, repeats for any amount of 
repetitions and counts the frequency of which each page is visited. It then uses this to estimate its PageRank

Distribution pagerank starts with an equal probability across all nodes and then updates the probabilities of each node
after every link which will distribute each node's probability equally across its outgoing link. It will then continue 
until the probabilities across all nodes stop changing.

# Optimization
To optimize this program I replaced the dictionary initialization with defaultdict module to improve runtime efficiency
by avoiding redundant key checks.

Pre opt:
Dist = 0.0433s
Stoch = 1.7412

Post opt:
Dist = 0.0412s
Stoch = 1.6341s



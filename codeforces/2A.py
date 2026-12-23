"""
A. Winner
time limit per test - 1 second
memory limit per test - 64 megabytes
The winner of the card game popular in Berland "Berlogging" is determined according to the following rules.
If at the end of the game there is only one player with the maximum number of points, he is the winner.
The situation becomes more difficult if the number of such players is more than one.
During each round a player gains or loses a particular number of points. In the course of the game the number
of points is registered in the line "name score", where name is a player's name, and score is the number of points
gained in this round, which is an integer number. If score is negative, this means that the player has lost in the round.
So, if two or more players have the maximum number of points (say, it equals to m) at the end of the game,
than wins the one of them who scored at least m points first. Initially each player has 0 points.
It's guaranteed that at the end of the game at least one player has a positive number of points.

Input
The first line contains an integer number n (1 ≤ n ≤ 1000), n is the number of rounds played. Then follow n lines,
containing the information about the rounds in "name score" format in chronological order,
where name is a string of lower-case Latin letters with the length from 1 to 32, and score is an integer
number between -1000 and 1000, inclusive.

Output
Print the name of the winner.

Examples ->

Input ->
3
mike 3
andrew 5
mike 2

Output ->
andrew

Input ->
3
andrew 3
andrew 2
mike 5

Output ->
andrew


"""
import sys

def solve():
    input_data = sys.stdin.read().splitlines()
    if not input_data:
        return

    n = int(input_data[0].strip())
    rounds = []
    final_scores = {}


    for i in range(1, n + 1):
        name, score_str = input_data[i].split()
        score = int(score_str)
        rounds.append((name, score))
        final_scores[name] = final_scores.get(name, 0) + score

    max_score = max(final_scores.values())
    top_players = {name for name, total in final_scores.items() if total == max_score}


    running_scores = {}
    for name, score in rounds:
        running_scores[name] = running_scores.get(name, 0) + score
        if name in top_players and running_scores[name] >= max_score:
            print(name)
            return

if __name__ == "__main__":
    solve()

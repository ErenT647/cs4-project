import argparse
import json
import xml.etree.ElementTree as ET 
import csv
import os

data = json.load(open("./data.json", 'r'))
divisions = data["scoreboard"]["divisions"]

'''
Data format: 
Score XML:
    1. Constest Standings is the overarching node
    2. Level below -> Team Standins
    3. Team standings contians all of the teams
    
    1. standingsHeader contains problem attribute -> all problems + data are contained here
'''
class Team: 
    correct = 0
    wrong = 0
    score = 0
    name = ""
    division = ""
    def __init__(self,  wrong, correct, name, division):
        self.name = name
        self.wrong = wrong
        self.correct = correct
        self.score = 60*correct - 5*wrong
        self.division = division

class ScoreData:
    path = data["scoreboard"]["path"]
    score_data = None
    def __init__(self):
        pass

    def initialize(self):
        global score_data, path
        try:
            score_data = ET.parse(path).getroot()
        except:
            print("It seems as though the score data file specified doesn't exist! Please try again.")
            return False
        return True

    def score_team(node):
        solved = int(node.find('solved').text)
        wrong = int(node.find('totalAttempts').text) - solved
        return 60*solved - 5*wrong

    def get_score(self, team):
        for node in self.score_data.find('contestStandings').find('teamStandings'):
            if node.find('teamName').text == team:
                return self.score_team(node), True
        print('Team does not exist. Please try again.')
        return None, False
    
    def add_solve(self, team, diff):
        for node in self.score_data.find('contestStandings').find('teamStandings'):
            if node.find('teamName').text == team:
                x = int(node.find('solved').text)
                node.find('solved').text = str(x+diff)
                return True
        print('Team does not exist. Please try again.')
        return False
    
    def cumulative_add_solve(self, teams):
        l = []
        for team in teams:
            if not self.add_solve(team, 1):
                print(f"{team} is not defined.")

    def unsolved_problems(self):
        for node in self.score_data.find('standingsHeader').findall('problem'):
            x = int(node.find('numberSolved').text)
            if x > 3:
                continue
            print(f"{node.find('title').text} open for clarifications:\n Number Solved: {x}\n Attempts: {node.find('attempts').text}\n")
    
    def sort_scores(self):
        novice = []
        advanced = []
        for node in self.score_data.find('contestStandings').find('teamStandings'):
            correct = node.find('solved')
            wrong = int(node.find('attempts').text) - correct
            name = node.find('teamName').text
            if node.find('groupName').text.lower == divisions[0].lower:
                novice.append(Team(wrong, correct, name, divisions[0]))
            else:
                advanced.append(Team(wrong, correct, name, divisions[1]))
        
        novice = sorted(novice, key = lambda x: (x.score, x.name, x.correct*1.0/(x.correct+x.wrong)))
        advanced = sorted(advanced, key = lambda x: (x.score, x.name, x.correct*1.0/(x.correct+x.wrong)))
        return novice, advanced
    
    def print_info(team: Team):
        print(f"{team.name}:")
        print(f"Division:..........{team.division}")
        print(f"Score:.............{team.score}")
        print(f"Attempts:..........{team.correct + team.wrong}")
        print(f"Wrong Attempts:....{team.wrong}")
        print(f"Correct Attempts:..{team.correct}")

    def create_csv(self):
        file = open("score_output.csv", "w", newline = '')
        novice, advanced = self.sort_scores()
        writer = csv.writer(file)
        output = [["TeamName", "Score", "# correct", "# wrong"], ["Novice"]]
        cnt = 1
        for team in novice:
            output.append([f"{cnt}. {team.name}", team.score, team.correct, team.wrong]) 
            cnt += 1

        cnt = 1
        output.append(["Advanced"])
        for team in advanced:
            output.append([f"{cnt}. {team.name}", team.score, team.correct, team.wrong]) 
            cnt += 1

        writer.writerows(output)

scores = ScoreData()
scores.initialize()
scores.unsolved_problems()
exit()
parser = argparse.ArgumentParser(
    prog = 'Scoreboard Handler for PC^2',
    description = 'Handles changing, sorting, and uploading scoreboard data for PC^2 contests.'
)


def main():
    main()

with open('./data.json', 'w') as dump_file:
    json.dump(data, dump_file)


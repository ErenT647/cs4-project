import csv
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
    def __str__(self):
        return f"{self.name} {self.score} {self.correct} {self.wrong}"

def sort_scores():
        novice = [Team(1, 1, "Team1", "Novice"), Team(1, 1, "Team0", "Advanced")]
        advanced = [Team(1, 2, "Team2", "Advanced")]
        '''
        for node in score_data.find('contestStandings').find('teamStandings'):
            correct = node.find('solved')
            wrong = int(node.find('attempts').text) - correct
            name = node.find('teamName').text
            if node.find('groupName').text.lower == divisions[0].lower:
                novice.append(Team(wrong, correct, name, divisions[0]))
            else:
                advanced.append(Team(wrong, correct, name, divisions[1]))
        '''
        novice = sorted(novice, key = lambda x: (x.score, x.name, x.correct*1.0/(x.correct+x.wrong)))
        advanced = sorted(advanced, key = lambda x: x.score)
        return novice, advanced

def create_csv():
        file = open("score_output.csv", "w", newline = '')
        novice, advanced = sort_scores()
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
create_csv()
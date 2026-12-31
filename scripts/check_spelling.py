#!/usr/bin/env python3
"""Find common misspellings, and words that stand twice in a row, in the Markdown files.

    scripts/check_spelling.py                    every page that Git knows
    scripts/check_spelling.py --except FOLDER    leaves out a folder or a file

This is no dictionary. It knows the English words that are most often written wrong, and nothing of French. Code and
links are not looked at. Standard library only, so any repository can run it with `python3 -I`.
"""

import argparse
import re
import subprocess
import sys
from pathlib import Path

# The wrong form, and the right one.
PAIRS = """
accessable:accessible accomodate:accommodate acheive:achieve accross:across adress:address
agressive:aggressive allready:already alot:a_lot alway:always amoung:among apparant:apparent appearence:appearance
arguement:argument assesment:assessment asyncronous:asynchronous availible:available avaliable:available basicly:basically
becuase:because beeing:being begining:beginning beleive:believe calender:calendar catagory:category changable:changeable
charachter:character cheif:chief collegue:colleague comming:coming commited:committed compatability:compatibility
completly:completely concious:conscious consistant:consistent containes:contains convienient:convenient curent:current
decison:decision definately:definitely defualt:default dependancy:dependency dependancies:dependencies depricated:deprecated
desciption:description develope:develop diffrent:different dissapear:disappear documention:documentation enviroment:environment
existance:existence explaination:explanation familar:familiar finaly:finally foriegn:foreign fourty:forty fullfil:fulfil
garantee:guarantee goverment:government gaurd:guard happend:happened heirarchy:hierarchy immediatly:immediately
implementaion:implementation independant:independent infomation:information instal:install intergrate:integrate
interupt:interrupt knowlege:knowledge lenght:length liason:liaison libary:library licenced:licensed maintainance:maintenance
managment:management millenium:millennium mispell:misspell neccessary:necessary necesary:necessary noticable:noticeable
occassion:occasion occured:occurred occurence:occurrence occuring:occurring ommit:omit paramter:parameter parralel:parallel
particulary:particularly perfomance:performance persistant:persistent posible:possible prefered:preferred priviledge:privilege
probaly:probably proccess:process programatically:programmatically publically:publicly recieve:receive recomend:recommend
refered:referred relevent:relevant repositry:repository reproducable:reproducible resouce:resource responsability:responsibility
seperate:separate seperately:separately shoud:should similiar:similar succesful:successful succesfully:successfully
supress:suppress suprise:surprise sucess:success syncronise:synchronise teh:the tempory:temporary thier:their threshhold:threshold
tommorow:tomorrow truely:truly unecessary:unnecessary untill:until usefull:useful verison:version vulnerabilty:vulnerability
wether:whether wich:which writting:writing yeild:yield
"""
WRONG = dict(pair.split(":") for pair in PAIRS.split())
CODE = re.compile(r"^(`{3,}|~{3,}).*?^\1|`[^`\n]*`|<!--.*?-->|\]\([^)]*\)|<[^>]*>|https?://\S+", re.DOTALL | re.MULTILINE)
WORD = re.compile(r"[^\W\d_]+(?:[’'-][^\W\d_]+)*")
# Words that may follow themselves: "had had", "that that".
TWICE = {"had", "that", "is", "do", "nous", "vous"}


def faults(text: str) -> list[tuple[int, str]]:
    """Each word that is wrong, with its line."""
    # What is left out keeps its line ends, so the numbers stay right. The mark keeps its neighbours apart.
    text = CODE.sub(lambda gone: " | " + "\n" * gone[0].count("\n"), text)
    found, before = [], None
    for word in WORD.finditer(text):
        line, small = text.count("\n", 0, word.start()) + 1, word[0].lower()
        if small in WRONG:
            found.append((line, f"{word[0]}: write {WRONG[small].replace('_', ' ')}"))
        between = text[before.end() : word.start()] if before else "|"
        # A heading may end with the word that its first sentence begins with.
        near = not between.strip() and between.count("\n") < 2
        if near and before[0].lower() == small and small not in TWICE:
            found.append((line, f"{word[0]} stands twice"))
        before = word
    return found


def main() -> int:
    """Read every page, and name each wrong word."""
    parser = argparse.ArgumentParser(description="Check the spelling of the Markdown files")
    parser.add_argument("--except", dest="left_out", action="append", default=[], metavar="PLACE", help="leave out a folder or a file")
    left_out = parser.parse_args().left_out
    said = subprocess.run(["git", "ls-files", "-z", "--", "*.md"], capture_output=True, text=True, check=True).stdout
    names = [name for name in said.split("\0") if name and not any(name == out or name.startswith(f"{out}/") for out in left_out)]
    found = [f"{name}:{line}: {fault}" for name in names for line, fault in faults(Path(name).read_text(encoding="utf-8"))]
    print("\n".join([*found, f"spelling: {len(names)} pages, {len(found)} faults"]))
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())

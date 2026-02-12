from time import *
import random as r

def mistake(test, userinput):
    error = 0
    for i in range(max(len(test), len(userinput))):
        try:
            if test[i] != userinput[i]:
                error += 1
        except:
            error += 1
    return error

def speed_time(time_s, time_e, userinput):
    time_r = round(time_e - time_s, 2)
    wpm = (len(userinput.split()) / time_r) * 60   # words per minute
    return time_r, wpm

test = [
"The quick brown fox jumps over the lazy dog while a bright wizard examines puzzling glyphs.",
"My cat stole my sandwich again, then stared at me like I owed him rent for daring to eat in his presence.","The lazy robot refused to clean the floor today, claiming it needed a mental health break from my messy lifestyle.",
"I tried doing yoga this morning, but my dog thought it was a new wrestling game and tackled me mid-stretch.",
"I asked my computer for help, and it froze immediately, proving once again that technology panics under the slightest pressure.","My alarm clock rang loudly, but my blanket held me hostage, insisting I stay in bed and reconsider life choices."
]

test1 = r.choice(test)

print("Type the following sentence as fast and accurately as you can:")
print()
print(F"{test1}")
print()
input("Press Enter when you are ready...")

time_s = time()
userinput = input("Start typing here:\n")
time_e = time()

error = mistake(test1, userinput)
time_r, wpm = speed_time(time_s, time_e, userinput)

accuracy = max(0, round((len(test1) - error) / len(test1) * 100, 2))

print("\nTime taken:", time_r, "seconds")
print("Your speed:", round(wpm, 2), "words per minute")
print("Number of mistakes:", error)
print("Accuracy:", accuracy, "%")
print("\nThank you for playing!")

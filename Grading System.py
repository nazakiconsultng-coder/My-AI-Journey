# -*- coding: utf-8 -*-
"""
Created on Wed Dec  9 01:09:40 2026

@author: Zakari Najeeb I
"""
# %% Grading System 3
while True:
  raw = input("Enter your score 0-100: (or tyoe 'q' to quit):").strip()
  if raw.lower() in ("q", "quit", "exit"):
      print("Exiting grading loop")
      break
  try:
        score = float(raw)
  except ValueError:
          print("Error: Please Enter a valid numerical score.")
          continue

  if not (0 <= score <=100):
          print("Error: Score must be between 0 and 100")
          continue
          
  if score >= 70:
            grade = "A"
  elif score >= 60:
            grade = "B"
  elif score >= 50:
            grade = "C"
  elif score >= 45:
            grade = "E"
  else:
            grade = "F"
  print(f"Grade: {grade}")

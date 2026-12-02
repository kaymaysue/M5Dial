import os, sys, io
import M5
from M5 import *
import m5ui
import lvgl as lv
from hardware import Rotary
import time



page0 = None
lblGok = None
lblHint = None
rotary = None


import random

gok = None
MAX_GETAL = 50
geheim = None
pogingen = None

victory_song = [
    (3000, 200),
    (4000, 200),
    (3000, 200),
    (4000, 200),
    (3000, 200),
    (4000, 500)
    ]

# Wat er op het scherm komt te staan na elke poging.
def hint_voor(gok):
  global MAX_GETAL, geheim, pogingen, page0, lblGok, lblHint, rotary
  if gok < geheim:
      Speaker.tone(5000, 300)
      return "Hoger!"
  elif gok > geheim:
      Speaker.tone(3000, 200)
      return "Lager!"
  else:
      speel_melodie(victory_song)
      return lblGok.set_text("WIN!")

# Start het spel opnieuw.
def nieuw_spel():
  global MAX_GETAL, geheim, pogingen, page0, lblGok, lblHint, rotary, gok
    
  rotary = Rotary()
  geheim = random.randint(1, MAX_GETAL)
  pogingen = 0

  lblGok.set_text("0")
  lblHint.set_text("Draai en druk")
  
  page0.screen_load()
  #print(f"Geheim: {geheim}")


#Bij WIN! wordt een melodie gespeeld
def speel_melodie(melodie):
  for freq, duur in melodie:
      Speaker.tone(freq, duur)
      time.sleep(0.5)
      


def setup():
  global page0, lblGok, lblHint, rotary, gok, MAX_GETAL, geheim, pogingen

  M5.begin()
  Widgets.setRotation(0)
  m5ui.init()
  page0 = m5ui.M5Page(bg_c=0xffffff)
  lblGok = m5ui.M5Label("0", x=103, y=89, text_c=0x000000, bg_c=0xffffff, bg_opa=0, font=lv.font_montserrat_48, parent=page0)
  lblHint = m5ui.M5Label("Draai en druk", x=57, y=154, text_c=0x000000, bg_c=0xffffff, bg_opa=0, font=lv.font_montserrat_18, parent=page0)

  rotary = Rotary()
  geheim = random.randint(1, MAX_GETAL)
  pogingen = 0
  page0.screen_load()

  #print(f"Geheim: {geheim}")

def loop():
  global page0, lblGok, lblHint, rotary, gok, MAX_GETAL, geheim, pogingen
  M5.update()
  gok = rotary.get_rotary_value()
  if gok < 1:
    gok = 1
  if gok > MAX_GETAL:
    gok = MAX_GETAL
  lblGok.set_text(str(gok))
  if BtnA.wasClicked():
    lblHint.set_text(hint_voor(gok))
    pogingen = pogingen + 1
    if gok == geheim:
      time.sleep(2)
      nieuw_spel()
    #Na 5 pogingen is het game over.
    if pogingen == 5:
      lblGok.set_text("LOSE")
      lblHint.set_text(f"Geheim was {geheim}")
      time.sleep(5)
      nieuw_spel()
    

if __name__ == '__main__':
  try:
    setup()
    while True:
      loop()
      
  except (Exception, KeyboardInterrupt) as e:
    try:
      m5ui.deinit()
      from utility import print_error_msg
      print_error_msg(e)
    except ImportError:
      print("please update to latest firmware")

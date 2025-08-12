from itertools import count

import keyboard
import os
import pyautogui as pg
from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
import time
import urllib.parse

browser = webdriver.Chrome()
paragraphs = []
num = 0
str_num = ""
urls = []
url_index = 0

def read_page():
    global paragraphs, num, str_num

    browser.get(urls[url_index])

    paragraphs = []
    num = 0
    str_num = ""

    print(browser.title)
    p_elements = browser.find_elements(By.TAG_NAME, "p")

    for p_element in p_elements:
        a_elements = p_element.find_elements(By.TAG_NAME, "a")

        refs = []
        for a_element in a_elements:
            refs.append({
                "text" : a_element.text,
                "ref" : a_element.get_attribute("href")
            })

        paragraphs.append({
            "text" : p_element.text,
            "refs" : refs
        })

    out_paragraph(num)


#if len(paragraphs) == 0:

#while True:
 #   key = keyboard.read_key()
  #  print(key)

def clear():
    global str_num

    os.system('cls' if os.name == 'nt' else 'clear')
    str_num = ""

def out_paragraph(i):
    clear()
    paragraph = paragraphs[i]
    print(f"{i + 1} {paragraph["text"]}")
    print("ссылки в параграфе:")

    refs = paragraph["refs"]

    for n in range(len(refs)):
        print(f" {i + 1}.{n + 1} {refs[n]["text"]} ({refs[n]["ref"]})")

    print("Up/Down - листать параграфы | Left/Right - вперёд/назад по ссылкам | Число + Enter - перейти по номеру ссылки | Esc - выход\n")

def on_up():
    global num

    if num > 0:
        num = num - 1
        out_paragraph(num)

def on_down():
    global num

    if num < len(paragraphs) - 1:
        num = num + 1
        out_paragraph(num)

def on_enter():
    global str_num, url_index

    if len(str_num) == 0:
        return

    try:
        ref_number = int(str_num)
        str_num = ""

        refs = paragraphs[num]["refs"]

        if ref_number <= 0 or ref_number > len(refs):
            return

        ref = refs[ref_number - 1]

        print(f"Переходим по ссылке: {ref["text"]} ({ref["ref"]})")

        del urls[url_index + 1:len(urls)]

        urls.append(ref["ref"])
        url_index = len(urls) - 1
        read_page()

    except ValueError:
        print(f"Not a number {str_num}")
        str_num = ""

def on_left():
    global url_index

    if url_index > 0:
        url_index -= 1
        print(f"Назад на: {urllib.parse.unquote(urls[url_index])}")
        read_page()

def on_right():
    global url_index

    if url_index < len(urls) - 1:
        url_index += 1
        print(f"Вперёд на: {urllib.parse.unquote(urls[url_index])}")
        read_page()

urls.append("https://ru.wikipedia.org/wiki/Солнечная_система")
read_page()

#pg.PAUSE = 0.0001

while True:
    event = keyboard.read_event()

    if event.event_type == keyboard.KEY_UP:
        if event.name == 'up':
            on_up()
        elif event.name == 'down':
            on_down()
        elif event.name == 'left':
            on_left()
        elif event.name == 'right':
            on_right()
        elif event.name == 'esc':
            break
        elif event.name == 'enter':
            on_enter()
        else:
            str_num += event.name

    #time.sleep(0.1)

#keyboard.add_hotkey('up', lambda: on_up())
#keyboard.add_hotkey('down', lambda: on_down())
#keyboard.add_hotkey('0, 1, 2, 3, 4, 5, 6, 7, 8, 9 ', lambda: on_digit())
#keyboard.wait("esc")

#while True:
    #cmd = input()
    #key = keyboard.read_key()
  #  if keyboard.is_pressed("down"):
 #           num += 1
    #        Out_Paragraph(num)
   # #print(key)

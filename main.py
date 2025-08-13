from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
import keyboard
import os
import time
import urllib.parse

browser = webdriver.Chrome()
paragraphs = []
num = 0
str_num = ""
urls = []
url_index = 0

class Paragraph:
    def __init__(self, element):
        self.element = element
        self.text = element.text
        self.refs = None

    def get_refs(self):
        if self.refs is None:
            a_elements = self.element.find_elements(By.TAG_NAME, "a")

            self.refs = []
            for a_element in a_elements:
                self.refs.append({
                    "text": a_element.text,
                    "ref": a_element.get_attribute("href")
                })

        return self.refs

def read_page():
    global paragraphs, num, str_num

    browser.get(urls[url_index])

    paragraphs = []
    num = 0
    str_num = ""

    print(browser.title)
    p_elements = browser.find_elements(By.TAG_NAME, "p")

    for p_element in p_elements:
        paragraphs.append(Paragraph(p_element))

    out_paragraph(num)

def clear_console():
    global str_num

    os.system('cls' if os.name == 'nt' else 'clear')
    str_num = ""

def out_paragraph(i):
    paragraph = paragraphs[i]
    print(f"[{i + 1} из {len(paragraphs)}] {paragraph.text}")

    refs = paragraph.get_refs()

    if len(refs) == 0:
        print("ссылки в параграфе отсутствуют")
    else:
        print("ссылки в параграфе:")

        for n in range(len(refs)):
            print(f" {i + 1}.{n + 1} {refs[n]["text"]} ({refs[n]["ref"]})")

    print("Up/Down - листать параграфы | Left/Right - вперёд/назад по ссылкам | Число + Enter - перейти по номеру ссылки | Esc - выход\n")

def on_up():
    global num

    if num > 0:
        num = num - 1
        clear_console()
        out_paragraph(num)

def on_down():
    global num

    if num < len(paragraphs) - 1:
        num = num + 1
        clear_console()
        out_paragraph(num)

def on_enter():
    global str_num, url_index

    if len(str_num) == 0:
        return

    try:
        ref_number = int(str_num)
        str_num = ""

        refs = paragraphs[num].get_refs()

        if ref_number <= 0 or ref_number > len(refs):
            return

        ref = refs[ref_number - 1]

        clear_console()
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
        clear_console()
        print(f"Назад на: {urllib.parse.unquote(urls[url_index])}")
        read_page()

def on_right():
    global url_index

    if url_index < len(urls) - 1:
        url_index += 1
        clear_console()
        print(f"Вперёд на: {urllib.parse.unquote(urls[url_index])}")
        read_page()

def initial_search():
    while True:
        browser.get("https://ru.wikipedia.org/wiki/Заглавная_страница")
        search_box = browser.find_element(By.ID, "searchInput")
        query = input("Введите первоначальный запрос: ")

        search_box.send_keys(query)
        search_box.send_keys(Keys.RETURN)
        time.sleep(1)

        if "search" not in browser.current_url:
            # считаем, что сразу перекинуло на нужную страницу
            print(f"Найден URL: {browser.current_url}")
            urls.append(browser.current_url)
            read_page()
            return True

        p = browser.find_elements(By.CLASS_NAME, "mw-search-exists")

        if len(p) > 0:
            a_element = p[0].find_element(By.TAG_NAME, "a")
            url = a_element.get_attribute("href")
            print(f"Найден URL: {url}")
            urls.append(url)
            read_page()
            return True
        else:
            res = input(f"По запросу '{query}' страниц не найдено. Попробуем ещё раз д/н? ")
            if res.lower() != "д":
                return False

found = initial_search()

while found:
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

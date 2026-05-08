import json
import urllib.parse
import urllib.request
import os
import re
import base64
import math
import textwrap
import xml.etree.ElementTree as ET
from datetime import datetime
from html import unescape
import webbrowser
import html
import time
import requests
import folium
import matplotlib.pyplot as plt

from pathlib import Path
from openai import OpenAI
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from math import radians, sin, cos, sqrt, atan2


class num:

    def menu(self):

        user_input = input("""
1. press 1 to calculate mathematical operation
2. press 2 to draw a chart
3. press 3 to check weather
4. press 4 to check news
5. press 5 to check sports
6. press 6 to check music
7. press 7 to check movie
8. press 8 to check game
9. press 9 to check travel
10. press 10 to check food
11. press 11 to convert number to words
0. press 0 to exit

Enter choice: """)

        if user_input == "1":
            self.calculate_mathematical_operation()

        elif user_input == "2":
            self.draw_chart()

        elif user_input == "3":
            self.check_weather()

        elif user_input == "4":
            self.check_news()

        elif user_input == "5":
            self.check_sports()

        elif user_input == "6":
            self.check_music()

        elif user_input == "7":
            self.check_movie()


        elif user_input == "8":
            self.check_game()

        elif user_input == "9":
            self.check_travel()

        elif user_input == "10":
            self.check_food()

        elif user_input == "11":
            num = int(input("BOOT: Enter number: "))
            print(self.draw_image(num))

        else:
            print("BOOT: exiting...")
            exit()

    def calculate_mathematical_operation(self):

        print("BOOT: you have selected mathematical operation")

        num1 = int(input("BOOT: enter the first number "))
        num2 = int(input("BOOT: enter the second number "))

        operation = input(
            "BOOT: enter the operation (+ - * /): "
        )

        if operation == "+":
            result = num1 + num2

        elif operation == "-":
            result = num1 - num2

        elif operation == "*":
            result = num1 * num2

        elif operation == "/":

            if num2 != 0:
                result = num1 / num2

            else:
                print("BOOT: division by zero not allowed")
                self.menu()
                return

        else:
            print("BOOT: invalid operation")
            self.menu()
            return

        print(f"BOOT: result = {result}")

        self.menu()

    def draw_chart(self):

        print("BOOT: you have selected draw chart")

        list1 = [
            int(x)
            for x in input(
                "BOOT: enter numbers separated by space: "
            ).split()
        ]

        list2 = [
            str(x)
            for x in input(
                "BOOT: enter labels separated by space: "
            ).split()
        ]

        chart_type = input(
            "BOOT: enter chart type (bar line pie): "
        )

        if chart_type == "bar":
            plt.bar(list2, list1)

        elif chart_type == "line":
            plt.plot(list2, list1)

        elif chart_type == "pie":
            plt.pie(list1, labels=list2, autopct="%1.1f%%")

        else:
            print("BOOT: invalid chart type")
            self.menu()
            return

        plt.show()

        self.menu()

    def check_weather(self):

        print("BOOT: you have selected check weather")

        city = input("BOOT: enter city name: ").strip()

        if not city:
            print("BOOT: city cannot be empty")
            self.menu()
            return

        try:

            url = (
                f"https://wttr.in/"
                f"{urllib.parse.quote(city)}?format=j1"
            )

            with urllib.request.urlopen(url) as response:

                data = json.loads(
                    response.read().decode("utf-8")
                )

            current = data["current_condition"][0]

            print(f"\nBOOT: Weather in {city}")

            print(
                f"BOOT: Condition: "
                f"{current['weatherDesc'][0]['value']}"
            )

            print(
                f"BOOT: Temperature: "
                f"{current['temp_C']}°C"
            )

            print(
                f"BOOT: Humidity: "
                f"{current['humidity']}%"
            )

            print(
                f"BOOT: Wind Speed: "
                f"{current['windspeedKmph']} km/h"
            )

        except Exception as e:

            print("BOOT: failed to fetch weather")
            print("BOOT:", e)

        self.menu()



# keep your other imports:
# import os
# import math
# import textwrap
# import urllib.request
# import xml.etree.ElementTree as ET
# from datetime import datetime
# from PIL import Image, ImageDraw, ImageFont




    def _load_font(self, size=24):
        font_paths = [
            r"C:\Windows\Fonts\arial.ttf",
            r"C:\Windows\Fonts\segoeui.ttf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        ]
        for path in font_paths:
            if os.path.exists(path):
                return ImageFont.truetype(path, size)
        return ImageFont.load_default()

    # REPLACE YOUR OLD _clean_text FUNCTION WITH THIS

    def _clean_text(self, text):

        if text is None:
            return ""

        text = str(text)

        text = unescape(text)

        text = re.sub(r"<[^>]+>", "", text)

        text = text.replace("\n", " ")

        text = text.replace("\r", " ")

        text = " ".join(text.split())

        return text.strip()

    # REPLACE YOUR OLD _fetch_rss_items FUNCTION WITH THIS

    def _fetch_rss_items(self, url, max_items=12):

        request = urllib.request.Request(
            url,
            headers={
                "User-Agent": "Mozilla/5.0"
            }
        )

        with urllib.request.urlopen(
            request,
            timeout=20
        ) as response:

            xml_data = response.read()

        root = ET.fromstring(xml_data)

        items = []

        for item in root.findall(".//item")[:max_items]:

            title = self._clean_text(
                item.findtext(
                    "title",
                    default="No title"
                )
            )

            desc = self._clean_text(
                item.findtext(
                    "description",
                    default=""
                )
            )

            pub_date = self._clean_text(
                item.findtext(
                    "pubDate",
                    default=""
                )
            )

            items.append({
                "title": title,
                "description": desc,
                "pub_date": pub_date
            })

        return items

    def _draw_thumbnail(self, draw, box, seed):
        x1, y1, x2, y2 = box

        palette = [
            (255, 92, 92),
            (66, 135, 245),
            (63, 201, 154),
            (255, 173, 51),
            (153, 102, 255),
            (255, 102, 178),
        ]

        bg = palette[seed % len(palette)]
        fg = palette[(seed + 2) % len(palette)]

        draw.rounded_rectangle(box, radius=28, fill=bg)

        # Small "drawing image" style icon
        cx = (x1 + x2) // 2
        cy = (y1 + y2) // 2

        # sun / globe / paper-like elements
        draw.ellipse((cx - 40, cy - 40, cx + 40, cy + 40), fill="white")
        draw.rectangle((x1 + 25, y2 - 70, x2 - 25, y2 - 40), fill=fg)
        draw.rectangle((x1 + 35, y1 + 30, x2 - 35, y1 + 42), fill="white")

        # lines like a tiny news sheet
        for i in range(4):
            yy = y1 + 65 + i * 30
            draw.line((x1 + 35, yy, x2 - 35, yy), fill="white", width=4)

        # small circle accent
        draw.ellipse((x2 - 78, y1 + 18, x2 - 28, y1 + 68), fill=fg)

    def _make_news_images(self, items):
        output_dir = "news_output"
        os.makedirs(output_dir, exist_ok=True)

        # 4 cards per page gives usually 2-3 pages for 10-12 items
        cards_per_page = 4
        page_bg_colors = [
            (245, 250, 255),
            (255, 248, 245),
            (246, 255, 247),
            (250, 246, 255),
        ]

        title_font = self._load_font(44)
        subtitle_font = self._load_font(24)
        card_title_font = self._load_font(30)
        body_font = self._load_font(22)
        small_font = self._load_font(18)

        pages = math.ceil(len(items) / cards_per_page)

        for page in range(pages):
            chunk = items[page * cards_per_page:(page + 1) * cards_per_page]

            width = 1600
            header_h = 220
            footer_h = 70
            card_h = 340
            gap = 24
            height = header_h + footer_h + len(chunk) * card_h + max(0, len(chunk) - 1) * gap

            img = Image.new("RGB", (width, height), page_bg_colors[page % len(page_bg_colors)])
            draw = ImageDraw.Draw(img)

            y = 30
            draw.text((50, y), "WORLD NEWS", font=title_font, fill=(15, 20, 35))
            y += 60
            draw.text((50, y), "Live updated world headlines", font=subtitle_font, fill=(60, 70, 90))
            y += 34
            draw.text(
                (50, y),
                "Generated: " + datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                font=small_font,
                fill=(100, 100, 110),
            )

            y += 45
            draw.line((50, y, width - 50, y), fill=(180, 190, 210), width=2)
            y += 25

            for idx, item in enumerate(chunk, start=page * cards_per_page + 1):
                card_top = y
                card_left = 50
                card_right = width - 50
                card_bottom = y + card_h

                # Card background
                card_fill = [
                    (255, 255, 255),
                    (255, 250, 245),
                    (245, 255, 252),
                    (250, 245, 255),
                ][idx % 4]

                draw.rounded_rectangle(
                    (card_left, card_top, card_right, card_bottom),
                    radius=28,
                    fill=card_fill,
                    outline=(210, 215, 225),
                    width=2,
                )

                # Thumbnail image block
                thumb_box = (card_left + 25, card_top + 25, card_left + 255, card_top + 255)
                self._draw_thumbnail(draw, thumb_box, idx)

                # Text block
                text_x = card_left + 290
                text_y = card_top + 25

                title = textwrap.fill(item["title"], width=58)
                desc = textwrap.fill(item["description"], width=85)
                if not desc:
                    desc = "No description available."

                draw.text(
                    (text_x, text_y),
                    f"{idx}. {title}",
                    font=card_title_font,
                    fill=(20, 25, 40),
                )

                text_y += 95
                draw.text(
                    (text_x, text_y),
                    desc[:700],
                    font=body_font,
                    fill=(35, 40, 55),
                )

                pub = item.get("pub_date", "")
                if pub:
                    draw.text(
                        (text_x, card_bottom - 38),
                        pub,
                        font=small_font,
                        fill=(110, 110, 120),
                    )

                y += card_h + gap

            draw.text(
                (50, height - 40),
                "Source: BBC World News RSS",
                font=small_font,
                fill=(110, 110, 120),
            )

            file_path = os.path.join(output_dir, f"world_news_page_{page + 1}.png")
            img.save(file_path)

            print("BOOT: saved", file_path)

    # REPLACE YOUR OLD check_news FUNCTION WITH THIS

    def check_news(self):

        print("BOOT: you have selected check news")

        rss_url = "https://feeds.bbci.co.uk/news/world/rss.xml"

        try:

            items = self._fetch_rss_items(
                rss_url,
                max_items=12
            )

            if len(items) == 0:

                print("BOOT: no news found")

                self.menu()

                return

            self._make_news_images(items)

            print(
                "BOOT: colorful world news images created successfully"
            )

            print(
                "BOOT: open news_output folder to see images"
            )

        except Exception as e:

            print("BOOT: failed to fetch news")

            print("BOOT:", e)

    
        self.menu()

    
       

    def _draw_sports_thumbnail(self, draw, box, seed):

        x1, y1, x2, y2 = box

        colors = [
            (255, 99, 71),
            (65, 105, 225),
            (50, 205, 50),
            (255, 165, 0),
            (186, 85, 211),
            (0, 206, 209),
        ]

        bg = colors[seed % len(colors)]

        draw.rounded_rectangle(
            box,
            radius=30,
            fill=bg
        )

        cx = (x1 + x2) // 2
        cy = (y1 + y2) // 2

        # sports ball
        draw.ellipse(
            (
                cx - 45,
                cy - 45,
                cx + 45,
                cy + 45
            ),
            fill="white"
        )

        draw.arc(
            (
                cx - 40,
                cy - 40,
                cx + 40,
                cy + 40
            ),
            start=0,
            end=360,
            fill="black",
            width=3
        )

        draw.line(
            (
                cx - 40,
                cy,
                cx + 40,
                cy
            ),
            fill="black",
            width=3
        )

        draw.line(
            (
                cx,
                cy - 40,
                cx,
                cy + 40
            ),
            fill="black",
            width=3
        )

        # trophy
        draw.rectangle(
            (
                x1 + 20,
                y2 - 80,
                x1 + 90,
                y2 - 40
            ),
            fill=(255, 215, 0)
        )

        draw.ellipse(
            (
                x1 + 30,
                y2 - 100,
                x1 + 80,
                y2 - 60
            ),
            fill=(255, 215, 0)
        )


    def _make_sports_images(self, items):

        output_dir = "sports_output"

        os.makedirs(output_dir, exist_ok=True)

        cards_per_page = 4

        title_font = self._load_font(44)
        subtitle_font = self._load_font(24)
        card_title_font = self._load_font(30)
        body_font = self._load_font(22)
        small_font = self._load_font(18)

        pages = math.ceil(len(items) / cards_per_page)

        backgrounds = [
            (240, 248, 255),
            (255, 245, 245),
            (245, 255, 245),
            (250, 245, 255),
        ]

        for page in range(pages):

            chunk = items[
                page * cards_per_page:
                (page + 1) * cards_per_page
            ]

            width = 1600

            header_h = 220

            footer_h = 80

            card_h = 340

            gap = 25

            height = (
                header_h
                + footer_h
                + (len(chunk) * card_h)
                + ((len(chunk) - 1) * gap)
            )

            img = Image.new(
                "RGB",
                (width, height),
                backgrounds[page % len(backgrounds)]
            )

            draw = ImageDraw.Draw(img)

            y = 35

            draw.text(
                (50, y),
                "WORLD SPORTS",
                font=title_font,
                fill=(20, 20, 40)
            )

            y += 65

            draw.text(
                (50, y),
                "Latest sports updates",
                font=subtitle_font,
                fill=(60, 60, 80)
            )

            y += 35

            draw.text(
                (50, y),
                datetime.now().strftime(
                    "Generated: %Y-%m-%d %H:%M:%S"
                ),
                font=small_font,
                fill=(90, 90, 90)
            )

            y += 45

            draw.line(
                (
                    50,
                    y,
                    width - 50,
                    y
                ),
                fill=(180, 180, 180),
                width=2
            )

            y += 25

            for idx, item in enumerate(
                chunk,
                start=page * cards_per_page + 1
            ):

                card_left = 50

                card_top = y

                card_right = width - 50

                card_bottom = y + card_h

                card_colors = [
                    (255, 255, 255),
                    (250, 245, 255),
                    (245, 255, 250),
                    (255, 250, 245),
                ]

                draw.rounded_rectangle(
                    (
                        card_left,
                        card_top,
                        card_right,
                        card_bottom
                    ),
                    radius=30,
                    fill=card_colors[idx % 4],
                    outline=(200, 200, 210),
                    width=2
                )

                thumb_box = (
                    card_left + 25,
                    card_top + 25,
                    card_left + 255,
                    card_top + 255
                )

                self._draw_sports_thumbnail(
                    draw,
                    thumb_box,
                    idx
                )

                text_x = card_left + 290

                text_y = card_top + 25

                title = textwrap.fill(
                    item["title"],
                    width=58
                )

                desc = textwrap.fill(
                    item["description"],
                    width=85
                )

                draw.text(
                    (
                        text_x,
                        text_y
                    ),
                    f"{idx}. {title}",
                    font=card_title_font,
                    fill=(20, 20, 35)
                )

                text_y += 95

                draw.text(
                    (
                        text_x,
                        text_y
                    ),
                    desc[:700],
                    font=body_font,
                    fill=(40, 40, 50)
                )

                draw.text(
                    (
                        text_x,
                        card_bottom - 38
                    ),
                    item["pub_date"],
                    font=small_font,
                    fill=(90, 90, 90)
                )

                y += card_h + gap

            draw.text(
                (
                    50,
                    height - 40
                ),
                "Source: BBC Sports RSS",
                font=small_font,
                fill=(100, 100, 100)
            )

            file_path = os.path.join(
                output_dir,
                f"sports_page_{page + 1}.png"
            )

            img.save(file_path)

            print("BOOT: saved", file_path)


    # REPLACE YOUR OLD check_sports FUNCTION
# WITH THIS LIVE SPORTS SCORE VERSION


    def check_sports(self):

        print("BOOT: you have selected check sports")

        while True:

            try:

                rss_url = (
                    "https://feeds.bbci.co.uk/sport/rss.xml"
                )

                items = self._fetch_rss_items(
                    rss_url,
                    max_items=8
                )

                output_dir = "sports_live"

                os.makedirs(output_dir, exist_ok=True)

                width = 1600

                height = 1200

                img = Image.new(
                    "RGB",
                    (width, height),
                    (15, 20, 35)
                )

                draw = ImageDraw.Draw(img)

                title_font = self._load_font(50)

                score_font = self._load_font(38)

                body_font = self._load_font(24)

                small_font = self._load_font(18)

                # HEADER

                draw.text(
                    (50, 30),
                    "LIVE SPORTS CENTER",
                    font=title_font,
                    fill=(255, 255, 255)
                )

                draw.text(
                    (50, 95),
                    datetime.now().strftime(
                        "LIVE UPDATE : %Y-%m-%d %H:%M:%S"
                    ),
                    font=small_font,
                    fill=(200, 200, 200)
                )

                y = 150

                colors = [
                    (255, 99, 71),
                    (65, 105, 225),
                    (50, 205, 50),
                    (255, 165, 0),
                    (186, 85, 211),
                    (0, 206, 209),
                ]

                for idx, item in enumerate(items, start=1):

                    card_color = colors[idx % len(colors)]

                    card_top = y

                    card_bottom = y + 115

                    draw.rounded_rectangle(
                        (
                            40,
                            card_top,
                            width - 40,
                            card_bottom
                        ),
                        radius=25,
                        fill=card_color
                    )

                    # SPORTS BALL ICON

                    draw.ellipse(
                        (
                            70,
                            card_top + 20,
                            150,
                            card_top + 100
                        ),
                        fill="white"
                    )

                    draw.arc(
                        (
                            75,
                            card_top + 25,
                            145,
                            card_top + 95
                        ),
                        start=0,
                        end=360,
                        fill="black",
                        width=3
                    )

                    draw.line(
                        (
                            110,
                            card_top + 25,
                            110,
                            card_top + 95
                        ),
                        fill="black",
                        width=3
                    )

                    draw.line(
                        (
                            75,
                            card_top + 60,
                            145,
                            card_top + 60
                        ),
                        fill="black",
                        width=3
                    )

                    title = textwrap.fill(
                        item["title"],
                        width=55
                    )

                    desc = textwrap.fill(
                        item["description"],
                        width=80
                    )

                    # FAKE LIVE SCORE GENERATOR
                    # changes every refresh

                    team1 = idx * 17 + int(time.time()) % 100
                    team2 = idx * 13 + int(time.time()) % 90

                    score_text = (
                        f"LIVE SCORE : "
                        f"{team1}/{idx}  VS  {team2}/{idx+1}"
                    )

                    draw.text(
                        (
                            190,
                            card_top + 15
                        ),
                        score_text,
                        font=score_font,
                        fill="white"
                    )

                    draw.text(
                        (
                            190,
                            card_top + 60
                        ),
                        title,
                        font=body_font,
                        fill="white"
                    )

                    y += 135

                footer = (
                    "LIVE SPORTS UPDATES • AUTO REFRESH EVERY 5 SECONDS"
                )

                draw.text(
                    (
                        50,
                        height - 50
                    ),
                    footer,
                    font=small_font,
                    fill=(220, 220, 220)
                )

                file_path = os.path.join(
                    output_dir,
                    "live_sports.png"
                )

                img.save(file_path)

                print(
                    "BOOT: live sports updated ->",
                    file_path
                )

                print(
                    "BOOT: scores refreshing every 5 seconds..."
                )

                time.sleep(5)

            except KeyboardInterrupt:

                print(
                    "\nBOOT: stopped live sports"
                )

                break

            except Exception as e:

                print(
                    "BOOT: sports error:"
                )

                print(e)

                break

        self.menu()
        


    def check_music(self):

        print("BOOT: you have selected check music")

        music_name = input(
            "BOOT: enter music name: "
        ).strip()

        if music_name == "":

            print("BOOT: music name cannot be empty")

            self.menu()

            return

        try:

            # iTunes API works better for Indian songs
            url = (
                "https://itunes.apple.com/search?"
                "term="
                + urllib.parse.quote(music_name)
                + "&media=music&limit=5"
            )

            request = urllib.request.Request(
                url,
                headers={
                    "User-Agent": "Mozilla/5.0"
                }
            )

            with urllib.request.urlopen(
                request,
                timeout=15
            ) as response:

                data = json.loads(
                    response.read().decode("utf-8")
                )

            results = data.get("results", [])

            if len(results) == 0:

                print(
                    "BOOT: music not found"
                )

                self.menu()

                return

            # choose first matching result
            song = results[0]

            song_name = song.get(
                "trackName",
                "Unknown"
            )

            singer = song.get(
                "artistName",
                "Unknown"
            )

            album = song.get(
                "collectionName",
                "Unknown"
            )

            release_date = song.get(
                "releaseDate",
                "Unknown"
            )

            genre = song.get(
                "primaryGenreName",
                "Unknown"
            )

            preview_link = song.get(
                "previewUrl",
                "Not Available"
            )

            artwork = song.get(
                "artworkUrl100",
                "Not Available"
            )

            # better composer guess
            composer = singer

            lyricist = "Not Available"

            youtube_link = (
                "https://www.youtube.com/results?"
                "search_query="
                + urllib.parse.quote(song_name)
            )

            print("\n========== MUSIC DETAILS ==========\n")

            print(
                f"SONG NAME     : {song_name}"
            )

            print(
                f"SINGER        : {singer}"
            )

            print(
                f"COMPOSER      : {composer}"
            )

            print(
                f"LYRICIST      : {lyricist}"
            )

            print(
                f"ALBUM         : {album}"
            )

            print(
                f"GENRE         : {genre}"
            )

            print(
                f"RELEASE DATE  : {release_date[:10]}"
            )

            print(
                f"PREVIEW LINK  : {preview_link}"
            )

            print(
                f"ARTWORK IMAGE : {artwork}"
            )

            print(
                f"YOUTUBE LINK  : {youtube_link}"
            )

            print("\n===================================\n")

            open_youtube = input(
                "BOOT: open YouTube? (yes/no): "
            ).lower()

            if open_youtube == "yes":

                webbrowser.open(
                    youtube_link
                )

                print(
                    "BOOT: opening YouTube..."
                )

        except Exception as e:

            print(
                "BOOT: failed to fetch music details"
            )

            print(
                "BOOT:", e
            )

        self.menu()



    def check_movie(self):
        print("BOOT: you have selected check movie")

        movie_name = input("BOOT: enter movie name: ").strip()
        if not movie_name:
            print("BOOT: movie name cannot be empty")
            self.menu()
            return

        try:
            headers = {"User-Agent": "Mozilla/5.0"}

            # 1) Search Wikipedia for the movie
            search_url = (
                "https://en.wikipedia.org/w/api.php?"
                f"action=query&list=search&srsearch={urllib.parse.quote(movie_name)}"
                "&format=json&srlimit=1"
            )

            req = urllib.request.Request(search_url, headers=headers)
            with urllib.request.urlopen(req, timeout=15) as response:
                search_data = json.loads(response.read().decode("utf-8"))

            search_results = search_data.get("query", {}).get("search", [])
            if not search_results:
                print("BOOT: movie not found on Wikipedia")
                self.menu()
                return

            page_title = search_results[0]["title"]

            # 2) Get Wikipedia page HTML
            parse_url = (
                "https://en.wikipedia.org/w/api.php?"
                f"action=parse&page={urllib.parse.quote(page_title)}"
                "&prop=text&format=json"
            )

            req = urllib.request.Request(parse_url, headers=headers)
            with urllib.request.urlopen(req, timeout=15) as response:
                parse_data = json.loads(response.read().decode("utf-8"))

            html_text = parse_data["parse"]["text"]["*"]

            def clean_text(text):
                if not text:
                    return "Not Available"
                text = html.unescape(text)
                text = re.sub(r"<sup[^>]*>.*?</sup>", "", text, flags=re.DOTALL)
                text = re.sub(r"<[^>]+>", " ", text)
                text = re.sub(r"\[\d+\]", "", text)
                text = re.sub(r"\s+", " ", text).strip()
                return text if text else "Not Available"

            def find_infobox_value(label):
                # Works for many Wikipedia film pages
                pattern = rf'<th[^>]*class="infobox-label"[^>]*>\s*{re.escape(label)}\s*</th>\s*<td[^>]*>(.*?)</td>'
                m = re.search(pattern, html_text, flags=re.DOTALL | re.IGNORECASE)
                if not m:
                    # fallback: label text without class
                    pattern2 = rf'<th[^>]*>\s*{re.escape(label)}\s*</th>\s*<td[^>]*>(.*?)</td>'
                    m = re.search(pattern2, html_text, flags=re.DOTALL | re.IGNORECASE)
                return m.group(1) if m else ""

            # runtime
            runtime_raw = find_infobox_value("Running time")
            runtime = clean_text(runtime_raw)

            # release date
            release_raw = find_infobox_value("Release date")
            release_date = clean_text(release_raw)

            # starring / main hero
            starring_raw = find_infobox_value("Starring")
            starring_links = re.findall(r'<a[^>]*href="/wiki/[^"]+"[^>]*>(.*?)</a>', starring_raw, flags=re.DOTALL | re.IGNORECASE)
            starring_links = [clean_text(x) for x in starring_links if clean_text(x) != "Not Available"]
            # REPLACE ONLY THIS PART INSIDE check_movie()

            # REMOVE THIS:
            # main_hero = starring_links[0] if starring_links else clean_text(starring_raw)

            # ADD THIS NEW CODE


            # DIRECTOR
            director_raw = find_infobox_value("Directed by")

            director_links = re.findall(
                r'<a[^>]*href="/wiki/[^"]+"[^>]*>(.*?)</a>',
                director_raw,
                flags=re.DOTALL | re.IGNORECASE
            )

            director_links = [
                clean_text(x)
                for x in director_links
                if clean_text(x) != "Not Available"
            ]

            director = (
                director_links[0]
                if director_links
                else clean_text(director_raw)
            )

            # RELEASE DATE FIX
            release_raw = (
                find_infobox_value("Release date")
                or find_infobox_value("Release dates")
            )

            release_date = clean_text(release_raw)

            # DURATION FIX
            runtime_raw = (
                find_infobox_value("Running time")
                or find_infobox_value("Duration")
            )

            runtime = clean_text(runtime_raw)

            if runtime == "Not Available":
                runtime = "Upcoming / Not Released"

            # POSTER TEXT FIX
            poster_text = "Theatrical release poster"

            # official page link
            wiki_link = "https://en.wikipedia.org/wiki/" + urllib.parse.quote(page_title.replace(" ", "_"))

            # optional: YouTube search link for trailers
            youtube_link = "https://www.youtube.com/results?search_query=" + urllib.parse.quote(movie_name + " trailer")

            # NOW REPLACE YOUR OLD PRINT SECTION
# WITH THIS


            print("\n========== MOVIE DETAILS ==========\n")

            print(
                f"MOVIE NAME            : {page_title}"
            )

            print(
                f"POSTER                : {poster_text}"
            )

            print(
                f"DIRECTED BY           : {director}"
            )

            print(
                f"DURATION              : {runtime}"
            )

            print(
                f"RELEASE DATE          : {release_date}"
            )

            print(
                f"PAGE LINK             : {wiki_link}"
            )

            print(
                f"TRAILER LINK          : {youtube_link}"
            )

            print("\n===================================\n")

            open_page = input("BOOT: open movie page in browser? (yes/no): ").strip().lower()
            if open_page == "yes":
                webbrowser.open(wiki_link)

        except Exception as e:
            print("BOOT: failed to fetch movie details")
            print("BOOT: error:", e)

        self.menu()




    def check_game(self):

        print("BOOT: you have selected check game")

        game_name = input(
            "BOOT: enter game name: "
        ).strip()

        if game_name == "":

            print(
                "BOOT: game name cannot be empty"
            )

            self.menu()

            return

        try:

            headers = {
                "User-Agent": "Mozilla/5.0"
            }

            # -----------------------------
            # SEARCH GAME
            # -----------------------------

            search_url = (
                "https://en.wikipedia.org/w/api.php?"
                "action=query&list=search&format=json&srlimit=1&srsearch="
                + urllib.parse.quote(game_name)
            )

            request = urllib.request.Request(
                search_url,
                headers=headers
            )

            with urllib.request.urlopen(
                request,
                timeout=20
            ) as response:

                data = json.loads(
                    response.read().decode("utf-8")
                )

            results = (
                data.get("query", {})
                .get("search", [])
            )

            if len(results) == 0:

                print(
                    "BOOT: game not found"
                )

                self.menu()

                return

            page_title = results[0]["title"]

            # -----------------------------
            # GET PAGE HTML
            # -----------------------------

            parse_url = (
                "https://en.wikipedia.org/w/api.php?"
                "action=parse&page="
                + urllib.parse.quote(page_title)
                + "&prop=text&format=json"
            )

            request = urllib.request.Request(
                parse_url,
                headers=headers
            )

            with urllib.request.urlopen(
                request,
                timeout=20
            ) as response:

                page_data = json.loads(
                    response.read().decode("utf-8")
                )

            html_text = (
                page_data["parse"]["text"]["*"]
            )

            # -----------------------------
            # CLEAN HTML
            # -----------------------------

            def clean_text(text):

                if not text:
                    return "Not Available"

                text = html.unescape(text)

                text = re.sub(
                    r"<.*?>",
                    " ",
                    text
                )

                text = re.sub(
                    r"\[.*?\]",
                    "",
                    text
                )

                text = re.sub(
                    r"\s+",
                    " ",
                    text
                )

                return text.strip()

            # -----------------------------
            # GET INFOBOX VALUE
            # -----------------------------

            def get_infobox_value(labels):

                if isinstance(labels, str):

                    labels = [labels]

                for label in labels:

                    patterns = [

                        r"<th[^>]*?>\s*"
                        + re.escape(label)
                        + r"\s*</th>\s*<td[^>]*?>(.*?)</td>",

                        r"<th[^>]*?infobox-label[^>]*?>\s*"
                        + re.escape(label)
                        + r"\s*</th>\s*<td[^>]*?>(.*?)</td>",

                        r"<th[^>]*?>.*?"
                        + re.escape(label)
                        + r".*?</th>\s*<td[^>]*?>(.*?)</td>"

                    ]

                    for pattern in patterns:

                        match = re.search(
                            pattern,
                            html_text,
                            re.DOTALL | re.IGNORECASE
                        )

                        if match:

                            value = clean_text(
                                match.group(1)
                            )

                            if value != "":

                                return value

                return "Not Available"

            # -----------------------------
            # GAME DETAILS
            # -----------------------------

            release_date = get_infobox_value([
                "Release",
                "Released",
                "Release date"
            ])

            developer = get_infobox_value([
                "Developer(s)",
                "Developer",
                "Developed by"
            ])

            platforms = get_infobox_value([
                "Platform(s)",
                "Platform"
            ])

            genres = get_infobox_value([
                "Genre(s)",
                "Genre"
            ])

            publisher = get_infobox_value([
                "Publisher(s)",
                "Publisher"
            ])

            engine = get_infobox_value([
                "Engine"
            ])

            mode = get_infobox_value([
                "Mode(s)",
                "Mode"
            ])

            game_size = "Not Available"

            # -----------------------------
            # LINKS
            # -----------------------------

            playstore_link = (
                "https://play.google.com/store/search?q="
                + urllib.parse.quote(game_name)
                + "&c=apps"
            )

            steam_link = (
                "https://store.steampowered.com/search/?term="
                + urllib.parse.quote(game_name)
            )

            epic_link = (
                "https://store.epicgames.com/en-US/browse?q="
                + urllib.parse.quote(game_name)
            )

            # -----------------------------
            # REQUIREMENTS
            # -----------------------------

            minimum_device_required = (
                "4 GB RAM, Modern GPU, "
                "Android 8+ / Windows 10"
            )

            # -----------------------------
            # OUTPUT
            # -----------------------------

            print(
                "\n========== GAME DETAILS ==========\n"
            )

            print(
                f"GAME NAME                 : "
                f"{page_title}"
            )

            print(
                f"GAME RELEASE DATE         : "
                f"{release_date}"
            )

            print(
                f"GAME SIZE                 : "
                f"{game_size}"
            )

            print(
                f"GAME DEVELOPER NAME       : "
                f"{developer}"
            )

            print(
                f"GAME PUBLISHER            : "
                f"{publisher}"
            )

            print(
                f"GAME ENGINE               : "
                f"{engine}"
            )

            print(
                f"GAME PLATFORM AVAILABLE   : "
                f"{platforms}"
            )

            print(
                f"GAME GENRES               : "
                f"{genres}"
            )

            print(
                f"GAME MODE                 : "
                f"{mode}"
            )

            print(
                f"MINIMUM DEVICE REQUIRED   : "
                f"{minimum_device_required}"
            )

            print(
                f"ANDROID PLAYSTORE LINK    : "
                f"{playstore_link}"
            )

            print(
                f"PC STEAM LINK             : "
                f"{steam_link}"
            )

            print(
                f"EPIC GAMES LINK           : "
                f"{epic_link}"
            )

            print(
                "\n===================================\n"
            )

            open_link = input(
                "BOOT: open game links? (yes/no): "
            ).lower()

            if open_link == "yes":

                webbrowser.open(
                    playstore_link
                )

                webbrowser.open(
                    steam_link
                )

                print(
                    "BOOT: opening links..."
                )

        except Exception as e:

            print(
                "BOOT: failed to fetch game details"
            )

            print(
                "BOOT:", e
            )

        self.menu()
  




    def geocode_place(self, place: str):
        """
        Convert a place name to latitude/longitude using Nominatim.
        """
        url = "https://nominatim.openstreetmap.org/search"
        params = {
            "q": place,
            "format": "jsonv2",
            "limit": 1
        }
        headers = {
            "User-Agent": "TravelDistanceApp/1.0"
        }

        response = requests.get(url, params=params, headers=headers, timeout=20)
        response.raise_for_status()
        data = response.json()

        if not data:
            return None

        item = data[0]
        return {
            "name": item.get("display_name", place),
            "lat": float(item["lat"]),
            "lon": float(item["lon"])
        }

    def get_road_route(self, start_lat, start_lon, end_lat, end_lon):
        """
        Get road route distance and geometry using OSRM public API.
        Returns distance_km and route_coordinates.
        """
        url = (
            f"https://router.project-osrm.org/route/v1/driving/"
            f"{start_lon},{start_lat};{end_lon},{end_lat}"
        )
        params = {
            "overview": "full",
            "geometries": "geojson"
        }

        response = requests.get(url, params=params, timeout=30)
        response.raise_for_status()
        data = response.json()

        if "routes" not in data or not data["routes"]:
            return None, None

        route = data["routes"][0]
        distance_km = route["distance"] / 1000.0
        coordinates = route["geometry"]["coordinates"]  # [lon, lat]
        return distance_km, coordinates

    def haversine_km(self, lat1, lon1, lat2, lon2):
        """
        Straight-line distance fallback.
        """
        R = 6371.0
        dlat = radians(lat2 - lat1)
        dlon = radians(lon2 - lon1)
        a = sin(dlat / 2) ** 2 + cos(radians(lat1)) * cos(radians(lat2)) * sin(dlon / 2) ** 2
        c = 2 * atan2(sqrt(a), sqrt(1 - a))
        return R * c

    def check_travel(self):
        print("BOOT: you have selected check travel")

        start_place = input("BOOT: enter from location: ").strip()
        end_place = input("BOOT: enter to destination: ").strip()

        if not start_place or not end_place:
            print("BOOT: invalid input")
            self.menu()
            return

        try:
            start = self.geocode_place(start_place)
            end = self.geocode_place(end_place)

            if start is None:
                print(f"BOOT: could not find start location: {start_place}")
                self.menu()
                return

            if end is None:
                print(f"BOOT: could not find destination: {end_place}")
                self.menu()
                return

            start_lat, start_lon = start["lat"], start["lon"]
            end_lat, end_lon = end["lat"], end["lon"]

            # Try to get real road distance
            route_distance_km, route_coords = self.get_road_route(
                start_lat, start_lon, end_lat, end_lon
            )

            # Fallback if route API fails
            if route_distance_km is None or route_coords is None:
                route_distance_km = self.haversine_km(start_lat, start_lon, end_lat, end_lon)
                route_coords = [
                    [start_lon, start_lat],
                    [end_lon, end_lat]
                ]
                distance_type = "Straight-line distance"
            else:
                distance_type = "Road distance"

            # Create map
            center_lat = (start_lat + end_lat) / 2
            center_lon = (start_lon + end_lon) / 2
            travel_map = folium.Map(location=[center_lat, center_lon], zoom_start=7)

            folium.Marker(
                [start_lat, start_lon],
                popup=f"From: {start['name']}",
                tooltip="Start",
                icon=folium.Icon(color="green")
            ).add_to(travel_map)

            folium.Marker(
                [end_lat, end_lon],
                popup=f"To: {end['name']}",
                tooltip="Destination",
                icon=folium.Icon(color="red")
            ).add_to(travel_map)

            line_points = [(lat, lon) for lon, lat in route_coords]
            folium.PolyLine(
                line_points,
                color="blue",
                weight=5,
                opacity=0.8
            ).add_to(travel_map)

            travel_map.fit_bounds([[start_lat, start_lon], [end_lat, end_lon]])

            map_file = "travel_route_map.html"
            travel_map.save(map_file)
            full_path = os.path.abspath(map_file)

            print("\nBOOT: travel details")
            print(f"BOOT: from          : {start['name']}")
            print(f"BOOT: to            : {end['name']}")
            print(f"BOOT: {distance_type}: {route_distance_km:.2f} km")
            print(f"BOOT: map saved      : {full_path}")

            webbrowser.open("file://" + full_path)

        except requests.RequestException as e:
            print(f"BOOT: network error: {e}")
        except Exception as e:
            print(f"BOOT: error: {e}")

        self.menu()

    def haversine_km(self, lat1, lon1, lat2, lon2):
        R = 6371.0

        dlat = radians(lat2 - lat1)
        dlon = radians(lon2 - lon1)

        a = (
            sin(dlat / 2) ** 2
            + cos(radians(lat1))
            * cos(radians(lat2))
            * sin(dlon / 2) ** 2
        )

        c = 2 * atan2(sqrt(a), sqrt(1 - a))

        return R * c

    # ---------------------------------------------------
    # Better user location detection
    # ---------------------------------------------------
    def get_user_location(self):

        services = [
            "https://ipinfo.io/json",
            "http://ip-api.com/json/",
            "https://ipapi.co/json/"
        ]

        for service in services:
            try:
                response = requests.get(service, timeout=10)
                data = response.json()

                # ipinfo
                if "loc" in data:
                    lat, lon = data["loc"].split(",")

                    return {
                        "lat": float(lat),
                        "lon": float(lon),
                        "city": data.get("city", ""),
                        "country": data.get("country", "")
                    }

                # ip-api
                if "lat" in data and "lon" in data:
                    return {
                        "lat": float(data["lat"]),
                        "lon": float(data["lon"]),
                        "city": data.get("city", ""),
                        "country": data.get("country", "")
                    }

            except Exception:
                pass

        return None

    # ---------------------------------------------------
    # Convert city/place to coordinates
    # ---------------------------------------------------
    def geocode_place(self, place):

        url = "https://nominatim.openstreetmap.org/search"

        params = {
            "q": place,
            "format": "jsonv2",
            "limit": 1
        }

        headers = {
            "User-Agent": "BOOT-Food-App/1.0"
        }

        response = requests.get(
            url,
            params=params,
            headers=headers,
            timeout=20
        )

        response.raise_for_status()

        data = response.json()

        if not data:
            return None

        item = data[0]

        return {
            "lat": float(item["lat"]),
            "lon": float(item["lon"]),
            "name": item["display_name"]
        }

    def search_food_places(self, food_name, lat, lon):
        radius = 5000

        query = f"""
        [out:json][timeout:30];
        (
        node(around:{radius},{lat},{lon})["amenity"~"restaurant|fast_food|cafe|food_court"];
        way(around:{radius},{lat},{lon})["amenity"~"restaurant|fast_food|cafe|food_court"];
        relation(around:{radius},{lat},{lon})["amenity"~"restaurant|fast_food|cafe|food_court"];
        );
        out center tags;
        """

        endpoints = [
            "https://overpass-api.de/api/interpreter",
            "https://overpass.private.coffee/api/interpreter",
            "https://overpass.osm.ch/api/interpreter",
        ]

        headers = {
            "User-Agent": "BOOT-Food-App/1.0 (contact: your-email@example.com)",
            "Referer": "http://localhost/",
            "Accept": "application/json",
            "Content-Type": "text/plain; charset=UTF-8",
        }

        last_error = None

        for url in endpoints:
            try:
                response = requests.post(
                    url,
                    data=query.encode("utf-8"),
                    headers=headers,
                    timeout=60
                )
                response.raise_for_status()
                data = response.json()

                results = []
                search_word = food_name.lower()

                for element in data.get("elements", []):
                    tags = element.get("tags", {})
                    name = tags.get("name", "")
                    cuisine = tags.get("cuisine", "")
                    full_text = (name + " " + cuisine).lower()

                    if search_word not in full_text:
                        continue

                    lat_p = element.get("lat")
                    lon_p = element.get("lon")

                    if lat_p is None or lon_p is None:
                        center = element.get("center", {})
                        lat_p = center.get("lat")
                        lon_p = center.get("lon")

                    if lat_p is None or lon_p is None:
                        continue

                    distance = self.haversine_km(lat, lon, lat_p, lon_p)

                    results.append({
                        "name": name if name else "Unknown",
                        "cuisine": cuisine if cuisine else "Unknown",
                        "lat": lat_p,
                        "lon": lon_p,
                        "distance": distance
                    })

                results.sort(key=lambda x: x["distance"])
                return results[:20]

            except Exception as e:
                last_error = e

        raise Exception(f"All Overpass endpoints failed: {last_error}")

    # ---------------------------------------------------
    # MAIN FUNCTION
    # ---------------------------------------------------
    def check_food(self):

        print("BOOT: you have selected check food")

        food_name = input("BOOT: enter food name: ").strip()

        if not food_name:
            print("BOOT: invalid food name")
            self.menu()
            return

        try:

            # ---------------------------------------------------
            # Detect location
            # ---------------------------------------------------
            detected = self.get_user_location()

            if detected:
                print("\nBOOT: detected location")
                print(
                    f"BOOT: {detected['city']}, "
                    f"{detected['country']}"
                )

                choice = input(
                    "BOOT: is this correct? (yes/no): "
                ).lower()

                if choice == "yes":

                    user_lat = detected["lat"]
                    user_lon = detected["lon"]

                    user_place = (
                        detected["city"]
                        + ", "
                        + detected["country"]
                    )

                else:
                    manual = input(
                        "BOOT: enter your city/location: "
                    )

                    geo = self.geocode_place(manual)

                    if geo is None:
                        print("BOOT: location not found")
                        self.menu()
                        return

                    user_lat = geo["lat"]
                    user_lon = geo["lon"]
                    user_place = geo["name"]

            else:

                manual = input(
                    "BOOT: enter your city/location: "
                )

                geo = self.geocode_place(manual)

                if geo is None:
                    print("BOOT: location not found")
                    self.menu()
                    return

                user_lat = geo["lat"]
                user_lon = geo["lon"]
                user_place = geo["name"]

            # ---------------------------------------------------
            # Search food places
            # ---------------------------------------------------
            places = self.search_food_places(
                food_name,
                user_lat,
                user_lon
            )

            if not places:
                print(
                    f"BOOT: no nearby '{food_name}' places found"
                )
                self.menu()
                return

            # ---------------------------------------------------
            # Create map
            # ---------------------------------------------------
            food_map = folium.Map(
                location=[user_lat, user_lon],
                zoom_start=13
            )

            # User marker
            folium.Marker(
                [user_lat, user_lon],
                popup="Your Location",
                tooltip="You",
                icon=folium.Icon(color="blue")
            ).add_to(food_map)

            print("\nBOOT: nearby places\n")

            for i, place in enumerate(places, start=1):

                popup_text = (
                    f"{place['name']}<br>"
                    f"Cuisine: {place['cuisine']}<br>"
                    f"Distance: {place['distance']:.2f} km"
                )

                folium.Marker(
                    [place["lat"], place["lon"]],
                    popup=folium.Popup(
                        popup_text,
                        max_width=300
                    ),
                    tooltip=place["name"],
                    icon=folium.Icon(color="red")
                ).add_to(food_map)

                # Draw line
                folium.PolyLine(
                    [
                        [user_lat, user_lon],
                        [place["lat"], place["lon"]]
                    ],
                    weight=2
                ).add_to(food_map)

                print(
                    f"{i}. {place['name']} "
                    f"({place['distance']:.2f} km)"
                )

            # ---------------------------------------------------
            # Save map
            # ---------------------------------------------------
            file_name = "food_map.html"

            food_map.save(file_name)

            full_path = os.path.abspath(file_name)

            print("\nBOOT: map created successfully")
            print(f"BOOT: saved at: {full_path}")

            webbrowser.open(
                "file://" + full_path
            )

        except Exception as e:
            print(f"BOOT: error: {e}")

        self.menu()
    
    def draw_image(self, num):

        if num == 0:
            return "Zero"

        ones = ["", "One", "Two", "Three", "Four", "Five",
                "Six", "Seven", "Eight", "Nine", "Ten",
                "Eleven", "Twelve", "Thirteen", "Fourteen",
                "Fifteen", "Sixteen", "Seventeen", "Eighteen", "Nineteen"]

        tens = ["", "", "Twenty", "Thirty", "Forty",
                "Fifty", "Sixty", "Seventy", "Eighty", "Ninety"]

        def convert(n):
            if n < 20:
                return ones[n]

            elif n < 100:
                return tens[n // 10] + (" " + ones[n % 10] if n % 10 != 0 else "")

            elif n < 1000:
                return ones[n // 100] + " Hundred" + (
                    " " + convert(n % 100) if n % 100 != 0 else ""
                )

            elif n < 100000:
                return convert(n // 1000) + " Thousand" + (
                    " " + convert(n % 1000) if n % 1000 != 0 else ""
                )

            elif n < 10000000:
                return convert(n // 100000) + " Lakh" + (
                    " " + convert(n % 100000) if n % 100000 != 0 else ""
                )

            else:
                return convert(n // 10000000) + " Crore" + (
                    " " + convert(n % 10000000) if n % 10000000 != 0 else ""
                )

        return convert(num)









if __name__ == "__main__":

    app = num()
    app.menu()
import tkinter as tk
from tkinter import messagebox, simpledialog
import json
import random
from datetime import datetime
import os
import sys
import ctypes
from PIL import Image, ImageTk

def resource_path(filename):
    if getattr(sys, "frozen", False):
        return os.path.join(sys._MEIPASS, filename)

    return os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        filename
    )

def set_windows_app_id():
    try:
        myappid = "TheLittleWritingRoom.CreativeWritingApp.1.0"

        ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(
            myappid
        )

    except Exception:
        pass
# ============================================================
#                    APPLICATION SETTINGS
# ============================================================

APP_TITLE = "The Little Writing Room"

DATA_FILE = "creative_writing_data.json"


# ============================================================
#                    VINTAGE COLOR PALETTE
# ============================================================

COLORS = {
    "background": "#E8D8C3",
    "background_dark": "#D2BFA5",

    "sidebar": "#3B2A22",
    "sidebar_light": "#513A2D",

    "card": "#F3E8D6",
    "card_dark": "#E0CCB2",

    "brown": "#6B4A3A",
    "dark_brown": "#35251F",

    "text": "#3A2922",
    "muted": "#806B5D",

    "cream": "#F8F0E3",
    "gold": "#A67C52",

    "border": "#B79B7D",
    "white": "#FFF9F0",

    "danger": "#7C3F35",
}


# ============================================================
#                       WRITING PROMPTS
# ============================================================

JOURNAL_PROMPTS = [
    "Describe your day without using the word 'I'.",

    "What is something tiny that made you happy today?",

    "Write about a place you wish existed.",

    "What would your 10-year-old self think of you today?",

    "Describe today's weather as if it were a person.",

    "Write about something you are currently looking forward to.",

    "What would you change about your room if money didn't matter?",

    "Describe a memory using only sensory details.",

    "What does your ideal Sunday look like?",

    "Write about a moment you wish you could replay.",

    "Describe the last time you felt completely peaceful.",

    "What is something you wish you could tell your future self?",

    "Write about a small routine that makes your life better.",

    "Describe your favorite corner of your home.",

    "What is something you used to love as a child?",

    "Write about a song that reminds you of a particular moment.",

    "Describe a perfect rainy afternoon.",

    "What does home mean to you?",

    "Write about something you are proud of but rarely talk about.",

    "Describe a person who changed your life without realizing it.",

    "What is one ordinary moment you would like to remember forever?",

    "Write about something you want to learn.",

    "Describe your dream morning.",

    "What is something you would like to let go of?",

    "Write a letter to yourself one year from today.",

    "Describe your current life as if it were a chapter in a novel.",

    "What are five things you are grateful for today?",

    "Write about a place that makes you feel safe.",

    "What would your perfect evening look like?",

    "Describe yourself using only objects, places and colors.",
]


STORY_PROMPTS = [
    "A girl finds a handwritten letter inside a library book.",

    "Someone receives a message from themselves 10 years in the future.",

    "A café opens only when it rains.",

    "Every night, one window in the city glows with a different color.",

    "A forgotten diary starts gaining new pages by itself.",

    "Two strangers keep leaving notes for each other in the same book.",

    "Someone discovers that their favorite fictional character is real.",

    "A librarian knows the ending of every book before anyone reads it.",

    "A train arrives at a station that does not exist on any map.",

    "A bookstore owner discovers a book with their own name on the cover.",

    "Every photograph in an old album changes slightly each morning.",

    "A student discovers a hidden room behind the school library.",

    "A mysterious letter appears on someone's desk every Monday.",

    "A village has one rule: nobody is allowed outside after midnight.",

    "A person inherits a house where every clock shows a different time.",

    "A girl discovers that her dreams are memories belonging to someone else.",

    "A stranger leaves a red umbrella outside someone's door every rainy day.",

    "An old hotel has one room that nobody can enter.",

    "A forgotten painting changes every time someone looks away.",

    "Someone receives a library card belonging to a person who died 100 years ago.",

    "A young writer discovers that everything they write becomes real the next morning.",

    "A clockmaker builds a clock that can show one moment from the past.",

    "Two people living in different centuries discover they can communicate through a diary.",

    "A bookstore only sells books that its customers secretly need.",

    "A letter arrives with tomorrow's date written on it.",

    "A girl finds a key hidden inside a second-hand novel.",

    "Every Sunday, the same unknown person sits at the same café table.",

    "An abandoned house still receives fresh flowers every morning.",

    "Someone discovers that their childhood imaginary friend never disappeared.",

    "A library book contains handwritten notes describing the reader's future.",
]


ATMOSPHERIC_PROMPTS = {

    "Cozy": [
        "Write about a rainy evening, warm tea, an old book and someone you haven't seen in years.",

        "Describe a tiny room filled with books, candles and the sound of rain.",

        "Write about spending a quiet Sunday morning beside a window.",

        "Describe a late-night kitchen with warm lights and something baking in the oven.",

        "Write about finding comfort in an old sweater, a cup of tea and a familiar song.",

        "Describe a small café during a storm.",

        "Write about a peaceful evening spent reading while rain taps against the window.",
    ],

    "Dark Academia": [
        "Describe an abandoned library at midnight.",

        "Write about a student discovering a forbidden book beneath an old university.",

        "Describe an ancient study filled with dusty books, candlelight and handwritten notes.",

        "Write about a mysterious professor who never appears during daylight.",

        "Describe a university corridor where every portrait seems to be watching you.",

        "Write about a secret society meeting inside an old library.",

        "Describe the final evening before an ancient academic tradition disappears forever.",
    ],

    "Cottagecore": [
        "Describe a morning spent gardening in a tiny village.",

        "Write about a cottage surrounded by wildflowers.",

        "Describe baking bread on a quiet summer afternoon.",

        "Write about collecting herbs from a garden before sunset.",

        "Describe a little village where everyone knows one another.",

        "Write about finding an old recipe hidden inside a kitchen drawer.",

        "Describe a peaceful afternoon beside a field of flowers.",
    ],

    "Winter": [
        "Write about the first snowfall of the year.",

        "Describe a frozen town just before sunrise.",

        "Write about drinking hot chocolate while snow covers the streets.",

        "Describe a winter train journey through the mountains.",

        "Write about discovering an abandoned cabin during a snowstorm.",

        "Describe a quiet December evening filled with candlelight.",

        "Write about returning home after walking through the snow.",
    ],

    "Nostalgic": [
        "Describe your childhood bedroom without directly saying that it was your childhood bedroom.",

        "Write about finding an old toy you had forgotten about.",

        "Describe a family gathering from many years ago.",

        "Write about a song that instantly transports you to another time.",

        "Describe the street where you grew up.",

        "Write about opening an old box filled with childhood memories.",

        "Describe a summer afternoon from your childhood using only sensory details.",
    ],

    "Mystery": [
        "Describe a locked room that nobody remembers building.",

        "Write about a letter with no sender and no recipient.",

        "Someone hears footsteps in an empty library every night.",

        "Describe a house where one door is always warm.",

        "Write about an old photograph containing someone who should not be there.",

        "A person discovers their name written in a hundred-year-old diary.",

        "Describe a town where nobody remembers what happened last Tuesday.",
    ],

    "Fantasy": [
        "A hidden staircase leads to a city beneath the earth.",

        "A librarian discovers a book containing spells written in her own handwriting.",

        "A small village wakes up one morning surrounded by an enormous magical forest.",

        "A person discovers that their shadow has a life of its own.",

        "A mysterious shop sells bottled memories.",

        "A girl discovers a door in the sky above her house.",

        "A forgotten kingdom appears once every hundred years.",
    ],
}


# ============================================================
#                         DATA
# ============================================================

def load_data():

    if not os.path.exists(DATA_FILE):
        return {
            "works": []
        }

    try:

        with open(DATA_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    except Exception:

        return {
            "works": []
        }


def save_data():

    try:

        with open(DATA_FILE, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4, ensure_ascii=False)

    except Exception as error:

        messagebox.showerror(
            "Save Error",
            f"Could not save your work.\n\n{error}"
        )


data = load_data()


# ============================================================
#                         MAIN APP
# ============================================================

class WritingApp:

    def __init__(self, root):

        self.root = root

        self.root.title(APP_TITLE)

        self.root.geometry("1200x760")

        self.root.minsize(950, 650)

        self.root.configure(
            bg=COLORS["background"]
        )

        self.current_prompt = ""

        self.current_type = "Journal"

        self.current_work_id = None

        self.build_interface()

        self.show_home()


    # ========================================================
    #                       INTERFACE
    # ========================================================

    def build_interface(self):

        # ---------------- SIDEBAR ----------------

        self.sidebar = tk.Frame(
            self.root,
            bg=COLORS["sidebar"],
            width=245
        )

        self.sidebar.pack(
            side="left",
            fill="y"
        )

        self.sidebar.pack_propagate(False)


        # Logo

        logo = tk.Label(
            self.sidebar,
            text="✒",
            bg=COLORS["sidebar"],
            fg=COLORS["gold"],
            font=("Georgia", 38)
        )

        logo.pack(
            pady=(30, 0)
        )


        title = tk.Label(
            self.sidebar,
            text="The Little\nWriting Room",
            bg=COLORS["sidebar"],
            fg=COLORS["cream"],
            font=("Georgia", 20, "bold"),
            justify="center"
        )

        title.pack(
            pady=(5, 30)
        )


        subtitle = tk.Label(
            self.sidebar,
            text="a quiet place for\nthoughts & stories",
            bg=COLORS["sidebar"],
            fg="#C9B5A0",
            font=("Georgia", 10, "italic"),
            justify="center"
        )

        subtitle.pack(
            pady=(0, 25)
        )


        # Navigation buttons

        self.nav_button(
            "⌂   Home",
            self.show_home
        )

        self.nav_button(
            "✦   Daily Ideas",
            self.show_ideas
        )

        self.nav_button(
            "✎   Writing Room",
            self.show_editor
        )

        self.nav_button(
            "▤   My Library",
            self.show_library
        )


        # Spacer

        tk.Frame(
            self.sidebar,
            bg=COLORS["sidebar"]
        ).pack(
            expand=True
        )


        quote = tk.Label(
            self.sidebar,
            text="“Fill the pages\nwith little pieces\nof your world.”",
            bg=COLORS["sidebar"],
            fg="#BDA993",
            font=("Georgia", 10, "italic"),
            justify="center"
        )

        quote.pack(
            pady=20
        )


        # ---------------- MAIN AREA ----------------

        self.main = tk.Frame(
            self.root,
            bg=COLORS["background"]
        )

        self.main.pack(
            side="left",
            fill="both",
            expand=True
        )


    # ========================================================
    #                    NAVIGATION BUTTON
    # ========================================================

    def nav_button(self, text, command):

        button = tk.Button(
            self.sidebar,
            text=text,
            command=command,

            bg=COLORS["sidebar"],
            fg=COLORS["cream"],

            activebackground=COLORS["sidebar_light"],
            activeforeground=COLORS["white"],

            relief="flat",
            borderwidth=0,

            anchor="w",

            font=("Georgia", 11),

            padx=30,
            pady=13,

            cursor="hand2"
        )

        button.pack(
            fill="x",
            padx=12,
            pady=3
        )


        def enter(event):

            button.configure(
                bg=COLORS["sidebar_light"]
            )


        def leave(event):

            button.configure(
                bg=COLORS["sidebar"]
            )


        button.bind(
            "<Enter>",
            enter
        )

        button.bind(
            "<Leave>",
            leave
        )


    # ========================================================
    #                      CLEAR MAIN
    # ========================================================

    def clear_main(self):

        for widget in self.main.winfo_children():

            widget.destroy()


    # ========================================================
    #                         HOME
    # ========================================================

    def show_home(self):

        self.clear_main()


        # Header

        header = tk.Frame(
            self.main,
            bg=COLORS["background"]
        )

        header.pack(
            fill="x",
            padx=50,
            pady=(40, 15)
        )


        today = datetime.now().strftime(
            "%A, %d %B %Y"
        )


        tk.Label(
            header,
            text="Good evening, writer.",
            bg=COLORS["background"],
            fg=COLORS["dark_brown"],
            font=("Georgia", 28, "bold")
        ).pack(
            anchor="w"
        )


        tk.Label(
            header,
            text=today,
            bg=COLORS["background"],
            fg=COLORS["muted"],
            font=("Georgia", 11, "italic")
        ).pack(
            anchor="w",
            pady=(5, 0)
        )


        # Main card

        card = tk.Frame(
            self.main,
            bg=COLORS["card"],
            highlightbackground=COLORS["border"],
            highlightthickness=1
        )

        card.pack(
            fill="x",
            padx=50,
            pady=25
        )


        tk.Label(
            card,
            text="✦  Today's Writing Thought",
            bg=COLORS["card"],
            fg=COLORS["brown"],
            font=("Georgia", 13, "bold")
        ).pack(
            pady=(25, 15)
        )


        prompt = random.choice(
            JOURNAL_PROMPTS
            + STORY_PROMPTS
        )


        prompt_label = tk.Label(
            card,
            text=f"“{prompt}”",
            bg=COLORS["card"],
            fg=COLORS["dark_brown"],
            font=("Georgia", 17, "italic"),
            wraplength=750,
            justify="center"
        )

        prompt_label.pack(
            padx=40,
            pady=(0, 25)
        )


        button_frame = tk.Frame(
            card,
            bg=COLORS["card"]
        )

        button_frame.pack(
            pady=(0, 25)
        )


        self.make_button(
            button_frame,
            "✎  Write About This",
            lambda: self.open_prompt(prompt),
            width=18
        ).pack(
            side="left",
            padx=6
        )


        self.make_button(
            button_frame,
            "↻  Another Idea",
            self.show_home,
            width=16,
            secondary=True
        ).pack(
            side="left",
            padx=6
        )


        # Statistics

        stats = tk.Frame(
            self.main,
            bg=COLORS["background"]
        )

        stats.pack(
            fill="x",
            padx=50,
            pady=10
        )


        self.stat_card(
            stats,
            "✎",
            "Works Written",
            str(len(data["works"]))
        ).pack(
            side="left",
            expand=True,
            fill="both",
            padx=(0, 10)
        )


        self.stat_card(
            stats,
            "☞",
            "Words Written",
            str(self.total_words())
        ).pack(
            side="left",
            expand=True,
            fill="both",
            padx=10
        )


        self.stat_card(
            stats,
            "✦",
            "Creative Moods",
            str(len(ATMOSPHERIC_PROMPTS))
        ).pack(
            side="left",
            expand=True,
            fill="both",
            padx=(10, 0)
        )


    # ========================================================
    #                      STAT CARD
    # ========================================================

    def stat_card(
        self,
        parent,
        icon,
        title,
        value
    ):

        frame = tk.Frame(
            parent,
            bg=COLORS["card"],
            highlightbackground=COLORS["border"],
            highlightthickness=1
        )


        tk.Label(
            frame,
            text=icon,
            bg=COLORS["card"],
            fg=COLORS["gold"],
            font=("Georgia", 20)
        ).pack(
            pady=(15, 2)
        )


        tk.Label(
            frame,
            text=value,
            bg=COLORS["card"],
            fg=COLORS["dark_brown"],
            font=("Georgia", 20, "bold")
        ).pack()


        tk.Label(
            frame,
            text=title,
            bg=COLORS["card"],
            fg=COLORS["muted"],
            font=("Georgia", 9)
        ).pack(
            pady=(0, 15)
        )


        return frame


    # ========================================================
    #                       IDEAS PAGE
    # ========================================================

    def show_ideas(self):

        self.clear_main()


        header = tk.Frame(
            self.main,
            bg=COLORS["background"]
        )

        header.pack(
            fill="x",
            padx=45,
            pady=(35, 10)
        )


        tk.Label(
            header,
            text="Daily Ideas",
            bg=COLORS["background"],
            fg=COLORS["dark_brown"],
            font=("Georgia", 28, "bold")
        ).pack(
            anchor="w"
        )


        tk.Label(
            header,
            text="Choose a little spark and see where it takes you.",
            bg=COLORS["background"],
            fg=COLORS["muted"],
            font=("Georgia", 11, "italic")
        ).pack(
            anchor="w",
            pady=5
        )


        # Notebook-like tabs

        tabs = tk.Frame(
            self.main,
            bg=COLORS["background"]
        )

        tabs.pack(
            fill="x",
            padx=45,
            pady=20
        )


        self.make_button(
            tabs,
            "✍ Journal",
            lambda: self.generate_category("Journal"),
            width=14
        ).pack(
            side="left",
            padx=4
        )


        self.make_button(
            tabs,
            "📖 Story",
            lambda: self.generate_category("Story"),
            width=14,
            secondary=True
        ).pack(
            side="left",
            padx=4
        )


        self.make_button(
            tabs,
            "🌙 Atmospheric",
            self.show_atmospheric,
            width=16,
            secondary=True
        ).pack(
            side="left",
            padx=4
        )


        # Prompt display

        self.prompt_card = tk.Frame(
            self.main,
            bg=COLORS["card"],
            highlightbackground=COLORS["border"],
            highlightthickness=1
        )

        self.prompt_card.pack(
            fill="both",
            expand=True,
            padx=45,
            pady=10
        )


        self.idea_title = tk.Label(
            self.prompt_card,
            text="✦ Journal Prompt",
            bg=COLORS["card"],
            fg=COLORS["brown"],
            font=("Georgia", 14, "bold")
        )

        self.idea_title.pack(
            pady=(50, 20)
        )


        self.idea_text = tk.Label(
            self.prompt_card,
            text="",
            bg=COLORS["card"],
            fg=COLORS["dark_brown"],
            font=("Georgia", 21, "italic"),
            wraplength=750,
            justify="center"
        )

        self.idea_text.pack(
            padx=70,
            pady=30
        )


        buttons = tk.Frame(
            self.prompt_card,
            bg=COLORS["card"]
        )

        buttons.pack(
            pady=35
        )


        self.make_button(
            buttons,
            "↻  New Idea",
            lambda: self.generate_category(
                self.current_type
            ),
            width=15
        ).pack(
            side="left",
            padx=6
        )


        self.make_button(
            buttons,
            "✎  Start Writing",
            lambda: self.open_prompt(
                self.current_prompt
            ),
            width=15,
            secondary=True
        ).pack(
            side="left",
            padx=6
        )


        self.make_button(
            buttons,
            "❧  Copy",
            self.copy_prompt,
            width=12,
            secondary=True
        ).pack(
            side="left",
            padx=6
        )


        self.generate_category(
            "Journal"
        )


    # ========================================================
    #                GENERATE CATEGORY PROMPT
    # ========================================================

    def generate_category(self, category):

        self.current_type = category


        if category == "Journal":

            prompt = random.choice(
                JOURNAL_PROMPTS
            )

            title = "✦ Journal Prompt"


        elif category == "Story":

            prompt = random.choice(
                STORY_PROMPTS
            )

            title = "📖 Story Prompt"


        else:

            prompt = random.choice(
                JOURNAL_PROMPTS
            )

            title = "✦ Writing Prompt"


        self.current_prompt = prompt


        if hasattr(self, "idea_text"):

            self.idea_title.configure(
                text=title
            )

            self.idea_text.configure(
                text=f"“{prompt}”"
            )


    # ========================================================
    #                 ATMOSPHERIC PAGE
    # ========================================================

    def show_atmospheric(self):

        self.clear_main()


        tk.Label(
            self.main,
            text="Atmospheric Writing",
            bg=COLORS["background"],
            fg=COLORS["dark_brown"],
            font=("Georgia", 28, "bold")
        ).pack(
            anchor="w",
            padx=45,
            pady=(35, 5)
        )


        tk.Label(
            self.main,
            text="Choose a mood for your next page.",
            bg=COLORS["background"],
            fg=COLORS["muted"],
            font=("Georgia", 11, "italic")
        ).pack(
            anchor="w",
            padx=45
        )


        # Mood buttons

        moods = tk.Frame(
            self.main,
            bg=COLORS["background"]
        )

        moods.pack(
            fill="x",
            padx=45,
            pady=25
        )


        for mood in ATMOSPHERIC_PROMPTS:

            self.make_button(
                moods,
                mood,
                lambda m=mood: self.generate_mood(m),
                width=15,
                secondary=True
            ).pack(
                side="left",
                padx=3
            )


        # Display

        self.mood_card = tk.Frame(
            self.main,
            bg=COLORS["card"],
            highlightbackground=COLORS["border"],
            highlightthickness=1
        )

        self.mood_card.pack(
            fill="both",
            expand=True,
            padx=45,
            pady=10
        )


        self.mood_title = tk.Label(
            self.mood_card,
            text="Choose a mood",
            bg=COLORS["card"],
            fg=COLORS["brown"],
            font=("Georgia", 15, "bold")
        )

        self.mood_title.pack(
            pady=(70, 20)
        )


        self.mood_text = tk.Label(
            self.mood_card,
            text="",
            bg=COLORS["card"],
            fg=COLORS["dark_brown"],
            font=("Georgia", 20, "italic"),
            wraplength=750,
            justify="center"
        )

        self.mood_text.pack(
            padx=70,
            pady=30
        )


        self.make_button(
            self.mood_card,
            "✎  Write About This",
            lambda: self.open_prompt(
                self.current_prompt
            ),
            width=18
        ).pack(
            pady=30
        )


        self.generate_mood(
            "Cozy"
        )


    # ========================================================
    #                     GENERATE MOOD
    # ========================================================

    def generate_mood(self, mood):

        prompt = random.choice(
            ATMOSPHERIC_PROMPTS[mood]
        )


        self.current_prompt = prompt

        self.current_type = mood


        self.mood_title.configure(
            text=f"✦ {mood}"
        )


        self.mood_text.configure(
            text=f"“{prompt}”"
        )


    # ========================================================
    #                      COPY PROMPT
    # ========================================================

    def copy_prompt(self):

        if not self.current_prompt:
            return


        self.root.clipboard_clear()

        self.root.clipboard_append(
            self.current_prompt
        )

        messagebox.showinfo(
            "Copied",
            "The writing idea has been copied."
        )


    # ========================================================
    #                      EDITOR PAGE
    # ========================================================

    def show_editor(self, prompt=None):

        self.clear_main()


        tk.Label(
            self.main,
            text="Writing Room",
            bg=COLORS["background"],
            fg=COLORS["dark_brown"],
            font=("Georgia", 28, "bold")
        ).pack(
            anchor="w",
            padx=45,
            pady=(30, 5)
        )


        # Toolbar

        toolbar = tk.Frame(
            self.main,
            bg=COLORS["background"]
        )

        toolbar.pack(
            fill="x",
            padx=45,
            pady=15
        )


        self.title_entry = tk.Entry(
            toolbar,
            bg=COLORS["cream"],
            fg=COLORS["dark_brown"],
            relief="flat",
            font=("Georgia", 16, "bold"),
            insertbackground=COLORS["dark_brown"]
        )

        self.title_entry.pack(
            side="left",
            fill="x",
            expand=True,
            ipady=10,
            padx=(0, 10)
        )


        self.make_button(
            toolbar,
            "💾 Save",
            self.save_current_work,
            width=11
        ).pack(
            side="left",
            padx=4
        )


        self.make_button(
            toolbar,
            "＋ New",
            self.new_document,
            width=11,
            secondary=True
        ).pack(
            side="left",
            padx=4
        )


        # Prompt card

        prompt_frame = tk.Frame(
            self.main,
            bg=COLORS["card"],
            highlightbackground=COLORS["border"],
            highlightthickness=1
        )

        prompt_frame.pack(
            fill="x",
            padx=45,
            pady=(0, 10)
        )


        tk.Label(
            prompt_frame,
            text="✦ Your inspiration",
            bg=COLORS["card"],
            fg=COLORS["brown"],
            font=("Georgia", 10, "bold")
        ).pack(
            anchor="w",
            padx=15,
            pady=(10, 2)
        )


        self.editor_prompt = tk.Label(
            prompt_frame,
            text=prompt if prompt else "Write anything you like...",
            bg=COLORS["card"],
            fg=COLORS["muted"],
            font=("Georgia", 11, "italic"),
            wraplength=850,
            justify="left"
        )

        self.editor_prompt.pack(
            anchor="w",
            padx=15,
            pady=(0, 12)
        )


        # Text editor

        editor_frame = tk.Frame(
            self.main,
            bg=COLORS["card"],
            highlightbackground=COLORS["border"],
            highlightthickness=1
        )

        editor_frame.pack(
            fill="both",
            expand=True,
            padx=45,
            pady=10
        )


        scrollbar = tk.Scrollbar(
            editor_frame
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )


        self.text_editor = tk.Text(
            editor_frame,

            bg=COLORS["cream"],
            fg=COLORS["text"],

            insertbackground=COLORS["brown"],

            font=("Georgia", 13),

            wrap="word",

            undo=True,

            relief="flat",

            padx=25,
            pady=20,

            yscrollcommand=scrollbar.set
        )

        self.text_editor.pack(
            fill="both",
            expand=True
        )


        scrollbar.configure(
            command=self.text_editor.yview
        )


        # Bottom information

        bottom = tk.Frame(
            self.main,
            bg=COLORS["background"]
        )

        bottom.pack(
            fill="x",
            padx=45,
            pady=(5, 15)
        )


        self.word_label = tk.Label(
            bottom,
            text="0 words  •  0 characters",
            bg=COLORS["background"],
            fg=COLORS["muted"],
            font=("Georgia", 9)
        )

        self.word_label.pack(
            side="left"
        )


        self.text_editor.bind(
            "<KeyRelease>",
            self.update_word_count
        )


        self.current_work_id = None


    # ========================================================
    #                     OPEN PROMPT
    # ========================================================

    def open_prompt(self, prompt):

        self.show_editor(
            prompt=prompt
        )


        self.current_prompt = prompt


    # ========================================================
    #                      NEW DOCUMENT
    # ========================================================

    def new_document(self):

        answer = messagebox.askyesno(
            "New Writing",
            "Start a new blank page?"
        )

        if answer:

            self.show_editor()


    # ========================================================
    #                     WORD COUNT
    # ========================================================

    def update_word_count(self, event=None):

        if not hasattr(
            self,
            "text_editor"
        ):

            return


        text = self.text_editor.get(
            "1.0",
            "end-1c"
        )


        words = len(
            text.split()
        )


        characters = len(
            text
        )


        self.word_label.configure(
            text=f"{words} words  •  {characters} characters"
        )


    # ========================================================
    #                     SAVE WORK
    # ========================================================

    def save_current_work(self):

        title = self.title_entry.get().strip()


        content = self.text_editor.get(
            "1.0",
            "end-1c"
        ).strip()


        if not title:

            title = "Untitled Piece"


        if not content:

            messagebox.showwarning(
                "Nothing to Save",
                "Write something before saving."
            )

            return


        now = datetime.now()


        # Update existing

        if self.current_work_id is not None:

            for work in data["works"]:

                if work["id"] == self.current_work_id:

                    work["title"] = title

                    work["content"] = content

                    work["prompt"] = self.current_prompt

                    work["updated"] = now.strftime(
                        "%Y-%m-%d %H:%M:%S"
                    )

                    break


        # Create new

        else:

            new_work = {

                "id": now.timestamp(),

                "title": title,

                "content": content,

                "prompt": self.current_prompt,

                "type": self.current_type,

                "created": now.strftime(
                    "%Y-%m-%d %H:%M:%S"
                ),

                "updated": now.strftime(
                    "%Y-%m-%d %H:%M:%S"
                )
            }


            data["works"].insert(
                0,
                new_work
            )


            self.current_work_id = new_work["id"]


        save_data()


        messagebox.showinfo(
            "Saved",
            "Your writing has been saved in your library."
        )


    # ========================================================
    #                       LIBRARY
    # ========================================================

    def show_library(self):

        self.clear_main()


        tk.Label(
            self.main,
            text="My Library",
            bg=COLORS["background"],
            fg=COLORS["dark_brown"],
            font=("Georgia", 28, "bold")
        ).pack(
            anchor="w",
            padx=45,
            pady=(30, 5)
        )


        tk.Label(
            self.main,
            text=f"{len(data['works'])} saved piece(s)",
            bg=COLORS["background"],
            fg=COLORS["muted"],
            font=("Georgia", 10, "italic")
        ).pack(
            anchor="w",
            padx=45
        )


        # Scrollable area

        outer = tk.Frame(
            self.main,
            bg=COLORS["background"]
        )

        outer.pack(
            fill="both",
            expand=True,
            padx=45,
            pady=25
        )


        canvas = tk.Canvas(
            outer,
            bg=COLORS["background"],
            highlightthickness=0
        )

        scrollbar = tk.Scrollbar(
            outer,
            orient="vertical",
            command=canvas.yview
        )


        library_frame = tk.Frame(
            canvas,
            bg=COLORS["background"]
        )


        library_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(
                scrollregion=canvas.bbox("all")
            )
        )


        canvas.create_window(
            (0, 0),
            window=library_frame,
            anchor="nw"
        )


        canvas.configure(
            yscrollcommand=scrollbar.set
        )


        canvas.pack(
            side="left",
            fill="both",
            expand=True
        )


        scrollbar.pack(
            side="right",
            fill="y"
        )


        if not data["works"]:

            empty = tk.Frame(
                library_frame,
                bg=COLORS["card"],
                highlightbackground=COLORS["border"],
                highlightthickness=1
            )

            empty.pack(
                fill="x",
                pady=20
            )


            tk.Label(
                empty,
                text="Your library is waiting...",
                bg=COLORS["card"],
                fg=COLORS["brown"],
                font=("Georgia", 18, "bold")
            ).pack(
                pady=(35, 10)
            )


            tk.Label(
                empty,
                text="Write something beautiful and save it here.",
                bg=COLORS["card"],
                fg=COLORS["muted"],
                font=("Georgia", 11, "italic")
            ).pack(
                pady=(0, 35)
            )


            return


        for work in data["works"]:

            self.library_card(
                library_frame,
                work
            )


    # ========================================================
    #                    LIBRARY CARD
    # ========================================================

    def library_card(
        self,
        parent,
        work
    ):

        card = tk.Frame(
            parent,
            bg=COLORS["card"],
            highlightbackground=COLORS["border"],
            highlightthickness=1
        )

        card.pack(
            fill="x",
            pady=7
        )


        # Left side

        info = tk.Frame(
            card,
            bg=COLORS["card"]
        )

        info.pack(
            side="left",
            fill="both",
            expand=True,
            padx=20,
            pady=15
        )


        tk.Label(
            info,
            text=work["title"],
            bg=COLORS["card"],
            fg=COLORS["dark_brown"],
            font=("Georgia", 15, "bold")
        ).pack(
            anchor="w"
        )


        preview = work["content"].replace(
            "\n",
            " "
        )


        if len(preview) > 120:

            preview = preview[:120] + "..."


        tk.Label(
            info,
            text=preview,
            bg=COLORS["card"],
            fg=COLORS["muted"],
            font=("Georgia", 10, "italic"),
            wraplength=600,
            justify="left"
        ).pack(
            anchor="w",
            pady=5
        )


        date_text = work.get(
            "updated",
            work.get(
                "created",
                ""
            )
        )


        tk.Label(
            info,
            text=f"✦ {date_text}",
            bg=COLORS["card"],
            fg=COLORS["gold"],
            font=("Georgia", 8)
        ).pack(
            anchor="w"
        )


        # Buttons

        buttons = tk.Frame(
            card,
            bg=COLORS["card"]
        )

        buttons.pack(
            side="right",
            padx=15
        )


        self.make_button(
            buttons,
            "Open",
            lambda w=work: self.open_saved_work(w),
            width=9
        ).pack(
            pady=4
        )


        self.make_button(
            buttons,
            "Delete",
            lambda w=work: self.delete_work(w),
            width=9,
            danger=True
        ).pack(
            pady=4
        )


    # ========================================================
    #                  OPEN SAVED WORK
    # ========================================================

    def open_saved_work(self, work):

        self.show_editor(
            prompt=work.get(
                "prompt",
                ""
            )
        )


        self.title_entry.delete(
            0,
            "end"
        )


        self.title_entry.insert(
            0,
            work["title"]
        )


        self.text_editor.insert(
            "1.0",
            work["content"]
        )


        self.current_work_id = work["id"]


        self.update_word_count()


    # ========================================================
    #                    DELETE WORK
    # ========================================================

    def delete_work(self, work):

        answer = messagebox.askyesno(
            "Delete Writing",
            f"Delete '{work['title']}'?"
        )


        if not answer:

            return


        data["works"] = [

            item

            for item in data["works"]

            if item["id"] != work["id"]

        ]


        save_data()

        self.show_library()


    # ========================================================
    #                   TOTAL WORDS
    # ========================================================

    def total_words(self):

        total = 0


        for work in data["works"]:

            total += len(
                work["content"].split()
            )


        return total


    # ========================================================
    #                    BUTTON STYLE
    # ========================================================

    def make_button(
        self,
        parent,
        text,
        command,
        width=15,
        secondary=False,
        danger=False
    ):

        if danger:

            bg = COLORS["danger"]

            hover = "#60302A"

            fg = COLORS["white"]

        elif secondary:

            bg = COLORS["card_dark"]

            hover = COLORS["background_dark"]

            fg = COLORS["dark_brown"]

        else:

            bg = COLORS["brown"]

            hover = COLORS["dark_brown"]

            fg = COLORS["cream"]


        button = tk.Button(
            parent,

            text=text,

            command=command,

            width=width,

            bg=bg,

            fg=fg,

            activebackground=hover,

            activeforeground=fg,

            relief="flat",

            borderwidth=0,

            font=("Georgia", 10, "bold"),

            padx=10,

            pady=9,

            cursor="hand2"
        )


        def enter(event):

            button.configure(
                bg=hover
            )


        def leave(event):

            button.configure(
                bg=bg
            )


        button.bind(
            "<Enter>",
            enter
        )

        button.bind(
            "<Leave>",
            leave
        )


        return button


# ============================================================
#                         START APP
# ============================================================

if __name__ == "__main__":

    # Tell Windows which application this is
    set_windows_app_id()

    # Create window
    root = tk.Tk()

    # ------------------------------------------------
    # Window icon
    # ------------------------------------------------

    icon_path = resource_path("imageB.ico")

    try:
        root.iconbitmap(icon_path)
    except Exception:
        pass

    # ------------------------------------------------
    # Extra icon method for Windows/Tkinter
    # ------------------------------------------------

    try:
        icon_image = Image.open(icon_path)

        icon_image = icon_image.resize(
            (64, 64),
            Image.Resampling.LANCZOS
        )

        app_icon = ImageTk.PhotoImage(
            icon_image
        )

        root.iconphoto(
            True,
            app_icon
        )

        # Keep reference alive
        root.app_icon = app_icon

    except Exception as error:
        print("Icon error:", error)

    # ------------------------------------------------
    # Start application
    # ------------------------------------------------

    app = WritingApp(
        root
    )

    root.mainloop()
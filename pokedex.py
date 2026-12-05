import sys
from pydoc import text

import requests
from PyQt5.QtWidgets import (QWidget, QApplication, QLabel, QVBoxLayout, QHBoxLayout, QPushButton,
                             QLineEdit, QGridLayout)
from PyQt5.QtGui import QPixmap, QIcon, QFont, QFontDatabase
from PyQt5.QtCore import Qt, QEvent, QTimer, QUrl, QSize
from PyQt5.QtMultimedia import QMediaContent, QMediaPlayer, QMediaPlaylist

icon = "Media/pokedex.png"
pixel_font = 'Media/PixelGame-R9AZe.otf'

# lets say that  i've added new amazing code here
class Pokemon:
    def __init__(self, data):
        self.id = data['id']
        self.name = data['name']
        self.default_sprite = data["sprites"]["front_default"]
        self.shiny_sprite = data["sprites"]["front_shiny"]

    def pokemon_data_names(self, id):
        url = f"https://pokeapi.co/api/v2/pokemon/{id}"
        data = requests.get(url).json()
        return data['name']

    def pokemon_list(self):
        url = f"https://pokeapi.co/api/v2/pokemon-species?limit=2000"
        data_json = requests.get(url).json()
        data = data_json
        return data


class PokeDex(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowIcon(QIcon(icon))
        self.setWindowTitle("PokeDex")

        self.setGeometry(700, 500, 400, 500)

        # Widgets
        self.pokemon_insert_name = QLineEdit("", self)
        self.pokemon_name_instruction = QLabel("Type the name, or id of your Pokemon: ", self)
        self.pokemon_info = QLabel("", self)
        self.up_button = QPushButton("^", self)
        self.down_button = QPushButton("⌄", self)
        self.right_button = QPushButton(">", self)
        self.left_button = QPushButton("<", self)
        self.find_button = QPushButton("Find", self)
        self.pokemon_image = QLabel("", self)
        self.pokemon_name_info = QLabel(self)
        self.pokemon_type1 = QLabel(self)
        self.pokemon_type2 = QLabel(self)
        self.pokemon_image.setWordWrap(True)
        self.pokemon_info.setWordWrap(True)
        self.pokemon_name_info.setWordWrap(True)

        self.first_in_exhibit = 0
        self.last_in_exhibit = 24
        self.first_picked = self.first_in_exhibit

        self.list_button = QPushButton(self)
        self.list_icon = QPixmap()

        self.pokemon_more_info = ""
        self.shiny_button = QPushButton(self)

        self.music_button = QPushButton(self)
        self.data = ""

        # Events
        self.pokemon_name_instruction.installEventFilter(self)
        self.pokemon_insert_name.installEventFilter(self)
        # Logics, and data
        self.shiny_on = False
        self.music_on_of = True
        self.list_mode_on = True
        self.text_instruction = True
        self.mute_icon = QPixmap()
        self.player = QMediaPlayer(self)
        self.playlist = QMediaPlaylist(self)
        self.shiny_pixmap = QPixmap()
        self.default_pixmap = QPixmap()
        self.image = QPixmap()
        self.icon1 = QPixmap()
        self.icon2 = QPixmap()
        self.current_pokemon = []
        self.timer = QTimer()
        self.last_pokemon = ""
        self.display_options = 0
        self.shiny_icon = QPixmap()
        self.pokemon_list = list()

        self.initUI()

    def initUI(self):
        # Layout
        hbox = QHBoxLayout()
        vbox = QVBoxLayout()
        button_box = QGridLayout()

        button_box.addWidget(self.up_button, 0, 1)
        button_box.addWidget(self.down_button, 2, 1)
        button_box.addWidget(self.right_button, 1, 2)
        button_box.addWidget(self.left_button, 1, 0)
        button_box.addWidget(self.find_button, 1, 1)

        hbox.addWidget(self.pokemon_info)
        hbox.addLayout(button_box)

        name_box = QGridLayout()
        name_box.addWidget(self.pokemon_name_instruction, 0, 0)
        name_box.addWidget(self.pokemon_insert_name, 0, 0)

        display_option_box = QHBoxLayout()
        display_option_box.addWidget(self.shiny_button, alignment=Qt.AlignLeft)
        display_option_box.addWidget(self.list_button, alignment=Qt.AlignRight)

        type_box = QHBoxLayout()
        type_box.addWidget(self.pokemon_type1)
        type_box.addWidget(self.pokemon_type2)

        dispaly_box = QVBoxLayout()
        dispaly_box.addWidget(self.pokemon_name_info)
        dispaly_box.addStretch()
        dispaly_box.addLayout(type_box)
        dispaly_box.addLayout(display_option_box)
        self.pokemon_image.setLayout(dispaly_box)

        vbox.addSpacing(30)
        vbox.addWidget(self.pokemon_image)
        vbox.addLayout(name_box)
        vbox.addLayout(hbox)

        self.setLayout(vbox)
        # names
        self.pokemon_insert_name.setObjectName("pokemon_insert_name")
        self.pokemon_name_instruction.setObjectName("pokemon_name_instruction")
        self.pokemon_info.setObjectName("pokemon_info")
        self.up_button.setObjectName("up_button")
        self.down_button.setObjectName('down_button')
        self.right_button.setObjectName("right_button")
        self.left_button.setObjectName("left_button")
        self.find_button.setObjectName("find_button")
        self.pokemon_image.setObjectName("pokemon_image")
        self.pokemon_name_info.setObjectName("pokemon_name_info")
        self.pokemon_type1.setObjectName('type1')
        self.pokemon_type2.setObjectName('type2')
        self.music_button.setObjectName('music_button')
        self.shiny_button.setObjectName('shiny_button')
        self.list_button.setObjectName('list_button')

        # StyleSheet
        self.setStyleSheet("""
        QWidget{
        background-color:hsl(355, 40%, 49%);
        }
        QLabel#pokemon_image{
        color:hsl(137, 36%, 23%);
        min-width:500px;
        min-height:630px;
        max-width:500px;
        max-height:630px;
        background-color:hsl(137, 36%, 53%);
        border-radius:5px;
        font-size:10px

        }
        QLabel#pokemon_name_info{
        font-size:40px;
        background-color:hsl(137, 36%, 53%);
        color:hsl(137, 36%, 23%);
        }
        QPushButton{
        background-color:hsl(202, 4%, 20%);
        font-size:30px;
        border-radius:5px;

        }
        QPushButton:hover{
        background-color:hsl(202, 4%, 30%);
        font-size:33px;
        border-radius:5px;
        }
        QPushButton#down_button{
        font-weight:bold;
        }
        QPushButton#find_button{
        font-size:10px;
        padding-top:15px;
        padding-bottom:15px;
        }

        QPushButton#music_button{
        background-color:hsl(355, 40%, 49%);
        }
        QPushButton#shiny_button{
        background-color:hsl(137, 36%, 53%);
        }
         QPushButton#list_button{
        background-color:hsl(137, 36%, 53%);
        }


        QLabel#type1{
        background-color:hsl(137, 36%, 53%);
        }
        QLabel#type2{
        background-color:hsl(137, 36%, 53%);
        }

        QLabel#pokemon_info{
        background-color:hsl(137, 36%, 53%);
        font-size:12px;
        color:hsl(137, 36%, 23%);
        border-radius:10px;
        margin:20px;
        min-width:300px;
        }
        QLabel#pokemon_name_instruction{
        background-color:hsl(137, 36%, 43%);
        font-size:10px;
        color:hsl(137, 36%, 23%);
        border-radius:10px;
        margin:10px;
        }
        QLineEdit#pokemon_insert_name{
        background-color:hsl(137, 36%, 43%);
        font-size:20px;
        color:hsl(137, 36%, 23%);
        border-radius:50px;
        margin:10px;
        }

        """)
        # Alignments

        # Fonts
        font_id = QFontDatabase.addApplicationFont("Media/PokemonGb-RAeo.ttf")




        font_family = QFontDatabase.applicationFontFamilies(font_id)[0]
        pixel_font_working = QFont(font_family)
        self.pokemon_name_info.setFont(pixel_font_working, )
        self.pokemon_info.setFont(pixel_font_working)
        self.pokemon_insert_name.setFont(pixel_font_working, )
        self.pokemon_name_instruction.setFont(pixel_font_working)
        self.find_button.setFont(pixel_font_working)
        self.pokemon_image.setFont(pixel_font_working)

        # versions
        self.all_groups = "red-blue',  'yellow',  'gold-silver',  'crystal',  'ruby-sapphire',  'emerald',  'firered-leafgreen',  'diamond-pearl',  'platinum',  'heartgold-soulsilver',  'black-white',  'colosseum',  'xd',  'black-2-white-2',  'x-y',  'omega-ruby-alpha-sapphire',  'sun-moon',  'ultra-sun-ultra-moon',  'lets-go-pikachu-lets-go-eevee',  'sword-shield',  'the-isle-of-armor',  'the-crown-tundra',  'brilliant-diamond-shining-pearl',  'legends-arceus',  'scarlet-violet',  'the-teal-mask',  'the-indigo-disk',  'red-green-japan',  'blue-japan',  'legends-za',  'mega-dimension',  'champions'"

        """
        group_url = "https://pokeapi.co/api/v2/version-group/?limit=40"
        groups_response = requests.get(group_url)
        groups = groups_response.json()
        groups = groups['results']
        for group in groups:
            self.all_groups += f" '{group['name']}', "
        print(self.all_groups)
        """

        # buttons
        self.find_button.clicked.connect(self.enter_pressed)

        self.pokemon_insert_name.returnPressed.connect(self.enter_pressed)
        self.right_button.clicked.connect(self.next_pokemon)
        self.left_button.clicked.connect(self.previous_pokemon)
        self.music_button.clicked.connect(self.mute_unmute)
        self.up_button.clicked.connect(self.up_button_clicked)
        self.down_button.clicked.connect(self.down_button_clicked)
        self.shiny_button.clicked.connect(self.shiny)
        self.list_button.clicked.connect(self.list_button_clicked)
        # Last Pokemon
        api = requests.get(f'https://pokeapi.co/api/v2/pokemon-species')
        pokemon_list = api.json()
        self.last_pokemon = int(pokemon_list["count"])
        # List of Pokemons
        pokemon_name = Pokemon.pokemon_list(self)['results']
        pokemon_list = (pokemon_name)
        for n in range(int(self.last_pokemon)):
            pokemon_url = pokemon_list[n]['url']
            pokemon_id = (pokemon_url).split("/")[-2]
            pokemon_name = pokemon_list[n]['name']
            self.pokemon_list.append((pokemon_id, pokemon_name))
        # Icons
        shiny_icon_url = "Media/shiny.png"
        self.shiny_icon.load(shiny_icon_url)
        shiny_icon_scaled = self.shiny_icon.scaled(40, 40)
        self.shiny_button.setIcon(QIcon(shiny_icon_scaled))
        self.shiny_button.setIconSize(QSize(40, 40))

        self.music_button.setFixedSize(20, 20)
        self.music()
        if self.music_on_of:
            self.mute_icon.load("Media/speaker_465293.png")
            mute = self.mute_icon
            self.music_button.setIcon(QIcon(mute))

        list_icon_path = "Media/list.png"
        self.list_icon.load(list_icon_path)
        list_icon_scaled = self.list_icon.scaled(80, 80)
        self.list_button.setIcon(QIcon(list_icon_scaled))
        self.list_button.setIconSize(QSize(40, 40))

        if self.list_mode_on:
            self.list_mode(0)
        print(self.first_in_exhibit)
        print(self.last_in_exhibit)

    def instruction(self):
        if self.text_instruction:
            self.instruction_vanish()
            self.text_instruction = False

    def wheelEvent(self, event):
        self.instruction()

        if self.first_picked < self.first_in_exhibit:
            self.first_picked = self.last_in_exhibit + 1
        elif self.first_picked > self.last_in_exhibit:
            self.first_picked = self.first_in_exhibit

        if self.list_mode_on:

            direction = event.angleDelta().y()
            if direction > 0:
                self.pick_pokemon(-1)
            elif direction < 0:
                self.pick_pokemon(1)
            self.list_mode(0)
            print(self.first_picked)

    def pick_pokemon(self, n):
        self.first_picked += n

        self.pokemon_insert_name.setText(str(self.first_picked))

    def list_button_clicked(self):

        if self.list_mode_on:
            self.more_info(0)
            self.list_mode_on = False
        else:
            self.list_mode(0)
            self.list_mode_on = True

    def down_button_clicked(self):
        self.instruction()
        if self.list_mode_on:
            self.list_mode(24)
            self.first_picked = self.first_in_exhibit
            self.pokemon_insert_name.setText(str(self.first_picked + 1))
        else:
            self.more_info(-1)

    def up_button_clicked(self):
        self.instruction()
        if self.list_mode_on:
            self.list_mode(-24)
            self.first_picked = self.first_in_exhibit
            self.pokemon_insert_name.setText(str(self.first_picked + 1))

        else:
            self.more_info(1)

    def list_mode(self, n):
        self.first_in_exhibit += n
        self.last_in_exhibit += n
        if self.first_in_exhibit < 0:
            self.first_in_exhibit = self.last_pokemon - 24
            self.last_in_exhibit = self.last_pokemon
        elif self.last_in_exhibit > self.last_pokemon:
            self.first_in_exhibit = 0
            self.last_in_exhibit = 24
        self.pokemon_name_info.hide()
        self.pokemon_type1.hide()
        self.pokemon_type2.hide()
        self.shiny_button.hide()

        pokemons = self.pokemon_list[self.first_in_exhibit:self.last_in_exhibit]

        text = """
        <div style='font-size:14px;text-align:Center;'> 
        <br>
        <b> Pokemons:</b><br>
        </p>
        <table align='center' style='font-size:14px:'>
        """

        for pokemon_id, pokemon_name in pokemons:
            if str(pokemon_id) == str(self.first_picked):
                text += f"""
                <tr>
                <td align='right'><u>{pokemon_id}#</u></td>
                <td align='left'><u>{pokemon_name}</u></td>
                <t/r>"""
            else:
                text += f"""
                <tr>
                <td align='right'>{pokemon_id}#</td>
                <td align='left'>{pokemon_name}</td>
                <t/r>"""

        text += """
        </table>
        </div>
         """
        self.pokemon_image.setText(text)

    def shiny(self):
        if not len(self.current_pokemon) == 0:
            if self.display_options == 0:

                shiny_sprite = requests.get(self.pokemon.shiny_sprite).content
                default_sprite = requests.get(self.pokemon.default_sprite).content

                if not self.shiny_on:
                    self.shiny_pixmap.loadFromData(shiny_sprite)
                    shiny_scaled = self.shiny_pixmap.scaled(400, 400)
                    self.pokemon_image.setPixmap(shiny_scaled)
                    self.shiny_on = True
                else:
                    self.default_pixmap.loadFromData(default_sprite)

                    default_scaled = self.default_pixmap.scaled(400, 400)
                    self.pokemon_image.setPixmap(default_scaled)
                    self.shiny_on = False
        else:
            print("You have to choose a Pokemon first!")

    def more_info(self, option):
        self.display_options += option
        if self.display_options == 2:
            self.display_options = -1
        elif self.display_options == -2:
            self.display_options = 1

        if not self.pokemon_insert_name.text() == '':
            if self.display_options == 1:

                self.pokemon_name_info.hide()
                self.pokemon_type1.hide()
                self.pokemon_type2.hide()
                self.shiny_button.hide()
                abilities = list(self.data['abilities'])
                text_format = f"""
                <div style=' padding:30px; '><br>
                <b>Abilities:</b> <br>
                """
                for n in range(len(abilities)):
                    ability_name = abilities[n]['ability']['name']

                    url = abilities[n]['ability']['url']
                    ability = requests.get(url)
                    abilities_data = ability.json()
                    ability_data = abilities_data['flavor_text_entries']
                    for entry in ability_data:
                        if entry['language']['name'] == 'en':
                            if entry['version_group']['name'] in self.all_groups:
                                ability_description = entry["flavor_text"]
                                text_format += f"Ability{n + 1}: {ability_name} - {ability_description} <br>"

                                break
                    text_format += "</div>"

                text_format += '<b>Moves:</b> <br>'
                sorted_moves = []
                move_names = []
                moves = self.data["moves"]
                for move in moves:
                    for version_group in move['version_group_details']:

                        if version_group['move_learn_method']['name'] == 'level-up':
                            move_name = (move['move']['name'])

                            move_level = (version_group['level_learned_at'])
                            if move_name not in move_names:
                                move_names.append(move_name)
                                to_sort = (move_level, move_name)
                                sorted_moves.append(to_sort)
                sorted_moves.sort()

                for lvl, name in sorted_moves:
                    text_format += f"{name} (lvl):{lvl}<br>"

                self.pokemon_image.setText(text_format)

                lvl = []
                for move in moves:
                    for version_group in move['version_group_details']:
                        if version_group['move_learn_method']['name'] == 'level-up':
                            lvl.append(version_group['level_learned_at'])





            elif self.display_options == -1:

                self.pokemon_image.setText("-1")
                self.pokemon_name_info.hide()
                self.pokemon_type1.hide()
                self.pokemon_type2.hide()

        if self.display_options == 0:
            self.pokemon_image.setText("")
            self.pokemon_name_info.show()
            self.shiny_button.show()
            self.pokemon_type1.show()
            self.pokemon_type2.show()
            self.pokemon_image.setAlignment(Qt.AlignCenter)
            self.get_pokemon_data()

    def mute_unmute(self):

        if self.music_on_of:
            self.mute_icon.load("Media/speaker_465293.png")
            mute = self.mute_icon
            self.music_button.setIcon(QIcon(mute))
            self.unmute()
            self.music_on_of = False
        else:
            self.mute_icon.load("Media/mute_465294.png")
            un_mute = self.mute_icon
            self.music_button.setIcon(QIcon(un_mute))
            self.mute()
            self.music_on_of = True

    def music(self):
        music_url = "Media/music.mp3"
        url = QUrl.fromLocalFile(music_url)
        content = QMediaContent(url)
        # self.player.setMedia(content)
        self.playlist.addMedia(content)
        self.playlist.addMedia(
            QMediaContent(QUrl.fromLocalFile('Media/16. Pokémon Gym～TV Anime Ver. (mp3cut.net) (1).mp3')))
        self.playlist.setPlaybackMode(QMediaPlaylist.Loop)
        self.player.setPlaylist(self.playlist)

        self.player.setVolume(10)
        self.player.play()

    def unmute(self):
        self.player.play()

    def mute(self):
        self.player.pause()

    def enter_pressed(self):
        if not self.pokemon_insert_name.text() == '':

            self.display_options = 0
            self.more_info(0)
        else:
            print("Insert Pokemon name on id!!!")

        # self.display_options = 0
        # self.more_info(0)

    def eventFilter(self, obj, event):
        if obj == self.pokemon_name_instruction and event.type() == QEvent.MouseButtonPress:

            self.instruction_vanish()
        elif obj == self.pokemon_insert_name and event.type() == QEvent.KeyPress:

            self.instruction_vanish()
        return super().eventFilter(obj, event)

    def get_pokemon_data(self):
        self.list_mode_on = False
        if not self.pokemon_insert_name.text() == '':
            name = self.pokemon_insert_name.text()
            name = name.lower()
            url = f"https://pokeapi.co/api/v2/pokemon/{name}"
            request = requests.get(url)
            if request.status_code == 200:

                self.data = request.json()
                self.pokemon_data(self.data)
            else:
                print("Pokemon was no found!!!")
        else:
            print('You have to choose the Pokemon first!!!')

    def next_pokemon(self):
        self.display_options = 0
        self.shiny_on = False
        self.list_mode_on = False
        if len(self.current_pokemon) == 0 or self.current_pokemon[-1] == self.last_pokemon:
            self.instruction_vanish()
            self.pokemon_insert_name.setText(f"{1}")
            self.timer.singleShot(10, lambda: self.more_info(0))
        elif len(self.current_pokemon) > 0:

            self.pokemon_insert_name.setText(f"{self.current_pokemon[-1] + 1}")
            self.timer.singleShot(10, lambda: self.more_info(0))

    def previous_pokemon(self):
        self.shiny_on = False
        self.display_options = 0
        self.list_mode_on = False
        if len(self.current_pokemon) == 0 or self.current_pokemon[-1] == 1:

            self.instruction_vanish()
            self.pokemon_insert_name.setText(f"{self.last_pokemon}")
            self.timer.singleShot(10, lambda: self.more_info(0))
        elif len(self.current_pokemon) > 0:
            self.pokemon_insert_name.setText(f"{self.current_pokemon[-1] - 1}")
            self.timer.singleShot(10, lambda: self.more_info(0))

    def pokemon_data(self, data):
        self.pokemon = Pokemon(data)

        id = data['id']
        self.current_pokemon.append(id)
        height = data['height']
        weight = data['weight']

        icon1_url = (data['types'][0]['type']['url'])
        icon1_id = (icon1_url.split('/')[-2])
        url_type1 = f"Type_sprites/{icon1_id}"
        self.icon1.load(url_type1)
        icon1_scaled = self.icon1.scaled(70, 40)
        self.pokemon_type1.setPixmap(icon1_scaled)
        self.pokemon_type1.setFixedSize(70, 40)

        if len(data['types']) == 1:
            self.pokemon_type2.hide()
        elif len(data['types']) == 2:
            self.pokemon_type2.show()
            icon2_url = data['types'][1]['type']['url']
            icon2_id = icon2_url.split("/")[-2]

            url_type2 = f"Type_sprites/{icon2_id}"
            self.icon2.load(url_type2)
            icon2_scaled = self.icon2.scaled(70, 40)
            self.pokemon_type2.setPixmap(icon2_scaled)
            self.pokemon_type2.setFixedSize(70, 40)

        # name
        self.pokemon_name_info.setText(f"{self.pokemon.name.upper()}")
        self.pokemon_name_info.setAlignment(Qt.AlignCenter)

        # basic info
        self.pokemon_info.setText(f"""
        <div style=' margin:0; padding:0; text-align:left;'>
            id=#{id}<br>
            average_height={height / 10}m<br>
            average-weight={weight / 10}kg
        </div>
        """)
        self.pokemon_info.setAlignment(Qt.AlignLeft)
        # sprites
        sprite_content = requests.get(self.pokemon.default_sprite).content
        self.image.loadFromData(sprite_content)
        image_scaled = self.image.scaled(400, 400)
        self.pokemon_image.setPixmap(image_scaled)

    def instruction_vanish(self):
        self.pokemon_name_instruction.hide()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    poke_dex = PokeDex()
    poke_dex.show()
    sys.exit(app.exec_())
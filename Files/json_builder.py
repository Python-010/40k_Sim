# json_builder.py
import engine, lookup

class Glossary:
    def __init__(self):
        pass
    def build(self):
        pass

class ID:
    def __init__(self):
        pass
    def build(self):
        pass

class Misc:
    def __init__(self):
        pass
    def build(self):
        pass

class Stratagems:
    def __init__(self):
        pass
    def build(self):
        pass

class Weapon:
    def __init__(self):
        # needed this loop to exit for carry_on = None
        for _ in [0]:
            self.exit_message = ""
            self.name = input("What is the weapon's name?\n").lower()
            if self.name == "JSONS/weapon.json":
                self.exit_message = "No."
                continue
            elif self.name in lookup.weapons_cache.keys():
                carry_on = input("This weapon exists: do you wish to update it? Enter nothing if not.\n")
            else:
                carry_on = input("This weapon doesn't exist: do you wish to create it? Enter nothing if not.\n")
            if carry_on in ["nothing", ""]:
                self.exit_message = "Edit aborted."
                continue
            profiles = int(input("Enter the number of profiles: "))
            self.profiles = {}
            for profile in range(profiles):
                if profiles == 1:
                    self.profile_name = "default"
                else:
                    self.profile_name = input(f"What is your profile's name? Profile {profile+1}/{profiles}\n").lower()
                stat_names = ["R", "A", "WS/BS", "S", "AP", "D"]
                stats = {}
                for stat in stat_names:
                    value = input(f"What is {(self.profile_name + "'s") if self.profile_name != "default" else "its"}"
                                  f" ({stat}) stat?\n").lower()
                    try:
                        value = int(value)
                    except ValueError:
                        value = value.upper()
                    stats[stat] = value
                keywords = []
                keyword_input = None
                while keyword_input != "":
                    keyword_input = input(f"What is {(self.profile_name + "'s") if self.profile_name != "default" else "its"}"
                          f" keywords? Input a keyword, or nothing to move on.\n").upper()
                    if keyword_input in lookup.glossary_cache.keys():
                        keywords.append(keyword_input)
                    elif keyword_input == "":
                        continue
                    else:
                        print("This keyword does not exist in our glossary.")
                        continue
                profile_package = stats, keywords
                self.profiles[self.profile_name] = list(profile_package)
        if self.exit_message != "":
            self.exit()
    def build(self):
        return self.profiles, [self.name]
    def exit(self):
        print(self.exit_message)
        raise KeyboardInterrupt()

class Unit:
    def __init__(self):
        pass
    def build(self):
        pass

if __name__ == '__main__':
    files = ["glossary", "id", "misc", "stratagems", "weapon", "unit"]
    classes = {
        "glossary": Glossary,
        "id": ID,
        "misc": Misc,
        "stratagems": Stratagems,
        "weapon": Weapon,
        "unit": Unit
    }

    iterations = int(input("Enter the number of changes: "))
    for i in range(iterations):
        file = engine.select(files)
        try:
            entry, name = classes[file]().build()
            # commented this bit out until it works, as it could break my precious data, prints it instead now
            # engine.write(entry, name, file)
            print(entry)
            del entry
        except KeyboardInterrupt:
            pass
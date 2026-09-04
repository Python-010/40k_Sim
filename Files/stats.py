# stats.py
import lookup, engine

class Army:
    def __init__(self, name):
        # set up name of army
        self.name = name


class Unit:
    def __init__(self, name, squad):
        # set up the name of the unit
        self.unit_name = name
        # set up how many models are in the unit
        self.model_count = engine.select(lookup.get_unit(name, "Squad Size"))
        # set up how many points this unit is
        self.points = self.value_for_size(lookup.get_unit(name, "Points"))
        # check out what optional swaps there are
        self.wargear_swaps = lookup.get_unit(name, "swaps")
        # check out what other datasheets there are in consumable attribute
        self.consumable = {
            "mandatory": lookup.get_unit(name, "other_datasheets"),
            "mandatory_no": 0
        }
        # find own faction
        self.faction = lookup.get_unit(name, "faction_keywords")
        # locate faction ability
        self.faction_abilities = [lookup.misc(i, "faction abilities") for i in self.faction]
        # confirm how many of each loadout swaps there are
        for i in range(len(self.wargear_swaps)):
            self.wargear_swaps[i]["cap"] = self.value_for_size(self.wargear_swaps[i]["cap"])
        # find how many other datasheets there are
        self.consumable["mandatory_no"] = sum(i["cap"] for i in self.consumable["mandatory"])
        # start generating models
        self.models = [ModelBuilder(name, squad, i, self).build() for i in range(self.model_count)]
        del self.consumable

    def value_for_size(self, values):
        # simplifies this code which finds the value in a list matched with their unit size
        return values[lookup.get_unit(self.unit_name, "Squad Size").index(self.model_count)]

class ModelBuilder:
    def __init__(self, name, squad, number, unit):
        # defines the unit, up to self.role should be self-explanatory
        self.unit_name = name
        self.squad = squad
        self.model_number = number
        self.unit = unit
        self.keywords = lookup.get_unit(name, "unit_keywords")
        self.abilities = lookup.get_unit(name, "abilities")
        self.faction = lookup.get_unit(name, "faction_keywords")
        # initializes role in unit and list of weapons held
        self.role = ""
        self.weapons = []

        self.mandatory_override()
        self.weapon_select()
        del self.loadout

    def mandatory_override(self):
        if self.unit.consumable["mandatory_no"] > 0:
            # pull a mandatory role from unit_consumable
            mandatory_model = self.unit.consumable["mandatory"][0]
            self.loadout = mandatory_model["loadout"]
            self.role = mandatory_model["role"]
            # sets stats to custom stats if exists, otherwise follows standard stats
            if mandatory_model["stats"] != None:
                self.stats = mandatory_model["stats"]
            else:
                self.stats = lookup.get_unit(self.unit_name, "stats")
            # checks if there are any more of this datasheet left, if not deletes from unit.consumable
            if mandatory_model["cap"] > 1:
                mandatory_model["cap"] -= 1
            else:
                self.unit.consumable["mandatory"].remove(mandatory_model)
            # one less mandatory datasheet to do
            self.unit.consumable["mandatory_no"] -= 1
        else:  # standard model
            self.stats = lookup.get_unit(self.unit_name, "stats")
            self.loadout = lookup.get_unit(self.unit_name, "loadout")

    def weapon_select(self):
        for weapon_choice in self.loadout:
            should_append = True
            # finds special loadouts and its details
            loop_special_loadouts = self.unit.wargear_swaps.copy()
            # if still carrying on default loadout, append weapon of choice to weapons
            for loadout_swap in loop_special_loadouts:
                if set(weapon_choice) & set(loadout_swap["loadout"][0]):
                    # ask if user wants to replace list 1 with list 2 (special loadout)
                    answer = engine.select([loadout_swap["loadout"][0], loadout_swap["loadout"][1]])
                    if answer == loadout_swap["loadout"][1]: # agreed to use special loadout
                        # checks if there are any more of this special loadout left, if not deletes from unit.swaps
                        if loadout_swap["cap"] > 1:
                            loadout_swap["cap"] -= 1
                        else:
                            self.unit.wargear_swaps.remove(loadout_swap)
                        # replace list 1 with list 2
                        swapped_choice = loadout_swap["loadout"][1]
                        for group in swapped_choice:
                            for weapon in group:
                                self.weapons.append(Weapon(weapon))
                        self.unit.points += loadout_swap["loadout"][2]
                        should_append = False
            if should_append:
                selected = Weapon(engine.select(weapon_choice))
                self.weapons.append(selected)

    def build(self):
        return Model(self.unit_name, self.squad, self.model_number, self.keywords, self.abilities,
                     self.faction, self.role, self.weapons, self.stats, self.unit)

class Model:
    def __init__(self, name, squad, model_number, keywords, abilities, faction, role, weapons, stats, unit):
        # unpack and done
        self.unit_name = name
        self.squad = squad
        self.model_number = model_number
        self.keywords = keywords
        self.abilities = abilities
        self.faction = faction
        self.role = role
        self.weapons = weapons
        self.stats = stats
        self.unit = unit

class Weapon:
    def __init__(self, name):
        self.name = name
        self.profiles = lookup.weapons(name)
        if len(self.profiles) == 1:
            self.choose("default")
            self.dynamic_profiles = False
        else:
            self.choose(list(self.profiles.keys())[0])
            self.dynamic_profiles = True

    def choose(self, profile):
        self.selected_profile = self.profiles[profile]
        self.stats = self.selected_profile["stats"]
        self.keywords = self.selected_profile["keywords"]
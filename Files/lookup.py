# lookup.py
import json

with open("JSONS/unit.json", "r") as file:
    unit_cache = json.load(file)
with open("JSONS/glossary.json", "r") as file:
    glossary_cache = json.load(file)
with open("JSONS/stratagems.json", "r") as file:
    stratagems_cache = json.load(file)
with open("JSONS/misc.json", "r") as file:
    misc_cache = json.load(file)
with open("JSONS/weapon.json", "r") as file:
    weapons_cache = json.load(file)
with open("JSONS/id.json", "r") as file:
    unit_id_cache = json.load(file)

def get_unit(name, param):
    return unit_cache[name][param]
def glossary():
    return glossary_cache
def stratagems():
    return stratagems_cache
def misc(name, category):
    return misc_cache[category][name]
def weapons(name):
    return weapons_cache[name]
def unit_id(category):
    return unit_id_cache[category]
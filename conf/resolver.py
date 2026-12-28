# conf/resolver.py

from utils.log import journal

def _expanding_configuration_(conf):
    res = {}
    for section in conf:
        res[section] = {} 
        for item in conf[section]:
            for key, value in item.items():
                res[section][key] = value
                return res

def merge(args,conf):
    build_option = {}
    #journal("debug",f"{args},{conf}")
    build_option.update(_expanding_configuration_(conf))
    return build_option

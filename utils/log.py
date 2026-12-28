#utils/log.py

LEVELS = {
	"DEBUG":0,
	"INFO":1,
	"WARN":2,
        "ERROR":3
}
CURRENT_LOG_LEVEL_LIMIT = LEVELS["DEBUG"]

def journal(level,message):
	level = level.upper()
	if level in LEVELS and LEVELS[level] >= CURRENT_LOG_LEVEL_LIMIT:
                level = level.capitalize()
                print(f"[ {level:^5} ] {message}")

if __name__ == "__main__":
        journal("error","Run this module directly is invalid")


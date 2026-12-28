#build.py

import sys
from cli.argument import Argument
from cli.parser import ArgumentParser,ArgumentParseExit
from cli.registry import ArgumentRegistry
from utils import shell
from utils.log import journal
from conf import loader

def main():
        
        #Parse command line argument
        registry = ArgumentRegistry()
        registry.register(Argument(name="jobs", flags=("-j", "--jobs"), value_type=int, default=4,nargs=1))
        registry.register(Argument(name="build", flags="build", choices=("--clean","--debug","--release"), required=True,nargs="?",default="debug",namespace="command"))
        registry.register(Argument(name="help", flags=("-h","--help"),action="help"))
        registry.register(Argument(name="javapath",flags="--java",value_type=str,default="%JAVA_HOME%bin",nargs=1))
        registry.register(Argument(name="min_sdk",flags=("--min-sdk","-m"),value_type=int,default=23,nargs=1))

        #journal("Debug",f"Registered arguments: {registry._arguments}")
        #journal("Debug",f"Registered Flags: {registry._flag_map}")

        parser = ArgumentParser(registry)
        try:
                parsed_options = parser.parse(sys.argv[1:])
                journal("debug",f"{parsed_options}")
        except ArgumentParseExit as e:
                if e.status == 1:
                        #replace this hardcode shit in the future
                        HELP_MESSAGE = """
Android Builder v0.0.1 alpha

A command-line tool for building and managing Android projects.

USAGE:
    Build.py <command> [file] [options]

COMMANDS:
    build       Build an Android project.

OPTIONS:
    -h, --help       Show this help message and exit.

ARGUMENTS:
    command      The operation to perform.
    file         The target project file or directory.

EXAMPLES:
    Build.py build project/ --release

Use 'Build.py <command> --help' for command-specific help.
"""
                        print(HELP_MESSAGE)
                        return e.status
                elif e.status == 2:
                        journal("error","too many command, specify one command each time")
                        return e.status
                elif e.status == 3:
                        journal("error","At least specify one command")
                        return e.status

                
        
        #Read configuration
        conf = loader.load()
        journal("debug",conf)

        #params = resolver.merge(conf,args)
        #task = orchestrator.synthesis(params)
        #runner.run(task)
        journal("info","Android Builder launched")
        shell.check_platform()
        return 0

if __name__ == "__main__":
	sys.exit(main())

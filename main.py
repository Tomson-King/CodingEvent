from IDE import *
import pygame
import os
import json


def code_init():
    with open("IDE/codes.json", "w") as code_file:
        files = ["code_1", "code_2", "code_3", "code_4", "code_5", "code_6"]
        code = {"codes": {f: {"Question": [""],"lang":"py","code": [""], "start": 0, "current": 0, "cursor_pos": 0} for f in files}}
        json.dump(code, code_file, indent=4)


def test():
    file = "test"
    lang = int(getch("Enter 1 for python 2 for c"))

    test_code = terminal_editor()
    clear_screen()
    code_runner(file, lang, test_code)
    clear_screen()


def pygame_display():
    lang="py"
    pygame.init()
    pygame.key.set_repeat(400, 40)
    screen = pygame.display.set_mode((0,0),pygame.FULLSCREEN)

    pygame.display.set_caption(f"Code Editor")
    clock = pygame.time.Clock()

    key = None

    running = True
    selected=0
    print_Question = True
    start_timer=0
    files = ["code_1", "code_2", "code_3", "code_4", "code_5", "code_6"]
    while running:
        screen.fill((18, 18, 20))
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                key = ("CLICK", event.pos)
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_F5:
                    key = "RUN"
                elif event.key == pygame.K_RETURN and (event.mod & pygame.KMOD_CTRL):
                    key = "RUN"
                elif event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_BACKSPACE:
                    key = pygame.K_BACKSPACE
                elif event.key == pygame.K_DELETE:
                    key = pygame.K_DELETE
                elif event.key == pygame.K_RETURN:
                    key = pygame.K_RETURN
                elif event.key == pygame.K_UP:
                    key = pygame.K_UP
                elif event.key == pygame.K_DOWN:
                    key = pygame.K_DOWN
                elif event.key == pygame.K_RIGHT:
                    key = pygame.K_RIGHT
                elif event.key == pygame.K_LEFT:
                    key = pygame.K_LEFT
                elif event.key == pygame.K_TAB:
                    key = pygame.K_TAB
                elif event.key == pygame.K_HOME:
                    key = pygame.K_HOME
                elif event.key == pygame.K_END:
                    key = pygame.K_END
                else:
                    if event.unicode and event.unicode.isprintable():
                        key = event.unicode
        
        file=files[selected]
        
        result ,lang ,selected,print_Question,start_timer= pygame_editor(screen, key, file,lang,selected,print_Question,start_timer)
        if isinstance(result, tuple):
            code, action = result
        else:
            code, action = result, None

        if action == "RUN":
            running = False

        key = None
        pygame.display.flip()
        clock.tick(60)

    with open("IDE/codes.json", "r") as f:
        code_files = json.load(f)
    code = code_files["codes"][file]["code"]

    test_code = "\n".join(code)
    pygame.quit()
    if(action!="RUN"):
        action="quit"
    return test_code,file,action,lang


if __name__ == "__main__":
    
    action=""
    
    while(action!="quit"):
        test_code,file,action,lang = pygame_display()
        if(action=="quit"):
            break
        if(action=="RUN"):
            clear_screen()
            code_runner(file, lang, test_code)
            clear_screen()
            print(lang)

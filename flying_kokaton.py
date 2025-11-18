import os
import sys
import pygame as pg

os.chdir(os.path.dirname(os.path.abspath(__file__)))


def main():
    pg.display.set_caption("はばたけ！こうかとん")
    screen = pg.display.set_mode((800, 600))
    clock  = pg.time.Clock()
    bg_img = pg.image.load("fig/pg_bg.jpg")
    bg_img2=pg.transform.flip(bg_img,True,False)
    tmr = 0

    dis_img=pg.image.load(("fig/3.png"))
    dis_img=pg.transform.flip(dis_img,True,False)
    mv_img=dis_img.get_rect()
    mv_img.center=300,200


    x=0
    mvx=-1
    while True:
        x=tmr
        if x>=3200:
            tmr=0
        for event in pg.event.get():
            if event.type == pg.QUIT: return
        # mvx=0
        mvy=0
        
        key_lst=pg.key.get_pressed()
        if key_lst[pg.K_UP]:
            mvy=-1
            # mv_img.move_ip((0,-1))
        if key_lst[pg.K_DOWN]:
            mvy=1
            # mv_img.move_ip((0,1))
        if key_lst[pg.K_RIGHT]:
            mvx=1
            # mv_img.move_ip((1,0))
        if key_lst[pg.K_LEFT]:
            mvx=-1
            # mv_img.move_ip((-1,0))
        # if (not key_lst[pg.K_UP] or not key_lst[pg.K_DOWN] or not key_lst[pg.K_LEFT]) and not key_lst[pg.K_RIGHT]:
            # mv_img.move_ip((-1,0))
            # mvx=-1
        mv_img.move_ip((mvx,mvy))
        mvx=-1

        screen.blit(bg_img, [-x, 0])
        screen.blit(bg_img2,[-x+1600,0])
        screen.blit(bg_img, [-x+3200, 0])    
        screen.blit(dis_img,mv_img)
        pg.display.update()
        tmr += 1        
        clock.tick(200)


if __name__ == "__main__":
    pg.init()
    main()
    pg.quit()
    sys.exit()
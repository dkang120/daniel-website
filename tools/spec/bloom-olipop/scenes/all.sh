cd /tmp/w; python3 s/art2.py key || exit 1
(python3 s/comp.py) & python3 s/posts.py; wait; python3 s/deck.py
montage o/D0[1-6].png -tile 2x3 -geometry 960x540+6+6 o/_v.jpg; montage o/D0[7-9].png o/D1*.png -tile 2x3 -geometry 960x540+6+6 o/_w.jpg

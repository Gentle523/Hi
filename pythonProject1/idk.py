class grandparent:
    height=160
    def about(self):
        print("I am a grandparent")

class parent(grandparent):
    h=grandparent.height+10
    def about_myself(self):
        print("I am a parent")

class kid(parent,grandparent):
    kidheight=(parent.h+grandparent.height)/2

Neil=kid()
print(Neil.kidheight)
#Neil.about()
def hlo(demo):
    
    def gs():
        demo()
        print("Good afternoon")
        
    return gs

@hlo
def demo():
    print("hlooooo python")
demo()



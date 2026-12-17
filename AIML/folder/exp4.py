facts = {"raining"}

rules = [
            ({"raining"},"wet_ground"),
            ({"wet_ground"} , "no_school")
]


def forward_chain( facts , rules):
    
    known = set(facts)
    
    changed =True
    
    while changed:
        
        changed = False
        
        for condition , conclusion in rules:
            if condition <= known and conclusion not in known:
                known.add(conclusion)
                changed = True
                print( condition , conclusion)
                
    return known


result = forward_chain(facts , rules)
print(result)




def backward_chain( goal , facts , rules):
    
    if goal in  facts:
        return True
    
    return any(
        conclusion == goal 
        and 
        all( backward_chain( condition , facts , rules)
            for condition in conditions 
            )
        for conditions ,conclusion in rules
    )
    
result = backward_chain("wet_ground" ,facts , rules)
print(result)

    
    
program="vvbbyobvroovbrvbyvrbbovobrybvbrvoyorrvbrvroybyoyyvyvrooyoyrobrrrboyvorybybyvbobyoyyvboybbrrobvboyorrovyyobrybovbovrvbvbvvbboyrbvyrbvvoybybvbrobyvvrvovooyyboovybbvyrbovrvyvvbvvvvbrboborvrbbvvbybovoryoboobyvvyvbvryyoooorbovbovorbrbrybrovbrbbyvrbbvbbyvboororrbobbyororryrovbobbovobyroybryvvybbbrybvobyvoyyrrbrvbroovryoybroybvybbbbryvoborbvbboovboovrrvvbbyorbboyvroorobyobyovyrboboyvbvyrvroyyvyvvovrvvvbbvbbbbvbobvvrbroyooryobvoyvyovroyybvyyyoovvborbobyrorrbrryvyyyvovvvyvbbyrrvoybobyrobobbobvyovvryvvbbobrrbrbyybooorbboybbrryvvrbbbovyyvvbboobbrvrvobvyvvvrvbrrvvyobyvvrbboyoobobyvyybvoyoobrbvbrrvrbrvbyyyyvrrbyovovvbobyoobvoyrryrryorvrvvbboboyyvobrvybvovovbryyyoobrvrybbryrrbrorvvrvoorbboyooyrvboyooooyoyrorboybbbbbbyvvrrrovbyybvryoryovvvrbbbbrbrryooryryobvbvvvybbbbrrrrbbooobrbyobybbboyoryrvobryboyvbryorrbryoyrrvoyyvbvoyvbvyoyvrbooorvbryoooorvrobobbbrybyvyovvoyyyvoboybyorrooyyvvvobyoybovvborrvyvvbbyvybryooobyvyobbyrbv"
waypoints="roygbv"
current_waypoint="r"
total=0

def pt1():
    for waypoint in program:
        final_distance=waypoints.index(waypoint)
        initial_distance=waypoints.index(current_waypoint)
        if final_distance < initial_distance:
            total+=(6-initial_distance)+final_distance
        elif initial_distance < final_distance:
            total+=final_distance-initial_distance
        else:
            total+=6
        current_waypoint=waypoint

def pt2():
    r,o,y,g,b,v=0,0,0,0,0,0
    for waypoint in program:
        match(waypoint):
            case "r": r+=1
            case "o": o+=1
            case "y": y+=1
            case "g": g+=1
            case "b": b+=1
            case "v": v+=1
            case _: pass
    total = 6*(r+o+y+g+b+v)-5
print(pt1(), pt2())

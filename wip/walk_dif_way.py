def walk_way(route):
    # 북/남, 동/서 이동 결과를 [north-south, east-west]로 반환
    return [route.count("N") - route.count("S"), route.count("E") - route.count("W")]

print(walk_way("NEEWSSENENW"))

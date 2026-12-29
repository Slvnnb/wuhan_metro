lines = {
    "2": ["Pangxiejia", "Xiaoguishan", "Hongshan Square", "Zhongnan Road", "Baotong Temple", "Jiedaokou"],
    "4": ["Wuchang Railway Station", "Meiyuan Xiaoqu", "Zhongnan Road", "Hongshan Square", "Chuhe Hanjie"],
    "7": ["Pangxiejia", "Xiaodongmen", "Wuchang Railway Station"]
}


def build_networks(lines):
    network = {}
    for line in lines:
        stations = lines[line]
        for i in range(len(stations)-1):
            s1 = stations[i]
            s2 = stations[i+1]
            if s1 not in network:
                network[s1] = []
            if s2 not in network[s1]:
                network[s1].append(s2)
            if s2 not in network:
                network[s2] = [] 
            if s1 not in network[s2]:
                network[s2].append(s1)           
    return network



test = print(build_networks(lines))
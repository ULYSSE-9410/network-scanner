#!/usr/bin/env python3
"""
Outil d'espionnage de masse !!!!!!😂😂.
"""

import socket
import subprocess
import platform

# petit script pour scanner mon reseau local et voir les appareils connectés
# et Voire si des ports sont ouverts sur les machines trouvées

# liste des ports que je veux tester (les plus connus)
ports_a_tester = [21, 22, 23, 25, 53, 80, 110, 143, 443, 445, 3306, 3389, 8080]

# correspondance de chaque port (jamais retenu par coeur)
noms_ports = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    143: "IMAP",
    443: "HTTPS",
    445: "SMB",
    3306: "MySQL",
    3389: "RDP",
    8080: "HTTP-alt"
}


def get_mon_ip():
    # astuce trouvée sur internet pour recuperer son ip locale
    # on se connecte "pour de faux" a google dns pour voir quelle ip on utilise
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.connect(("8.8.8.8", 80))
    ip = s.getsockname()[0]
    s.close()
    return ip


def ping(ip):
    # sous windows la commande ping n'a pas les memes options que sous linux
    if platform.system().lower() == "windows":
        commande = ["ping", "-n", "1", "-w", "500", ip]
    else:
        commande = ["ping", "-c", "1", "-W", "1", ip]

    # on lance la commande et on regarde si ca a marché ou pas
    reponse = subprocess.run(commande, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    if reponse.returncode == 0:
        return True
    else:
        return False


def scanner_reseau():
    mon_ip = get_mon_ip()
    print("Mon ip locale est : " + mon_ip)

    # je recupere les 3 premiers chiffres de mon ip
    # genre si mon ip est 192.168.1.42 je vais avoir "192.168.1."
    morceaux = mon_ip.split(".")
    base_ip = morceaux[0] + "." + morceaux[1] + "." + morceaux[2] + "."

    print("Je scanne le réseau " + base_ip + "0/24 ...")
    print("La patience est une vertue, y a 254 ip a tester)")
    print("")

    hotes_trouves = []

    # je teste toutes les ip de .1 a .254
    for i in range(1, 255):
        ip_a_tester = base_ip + str(i)
        est_actif = ping(ip_a_tester)

        if est_actif:
            print("Appareil trouvé : " + ip_a_tester)
            hotes_trouves.append(ip_a_tester)

    print("")
    print("Scan terminé, " + str(len(hotes_trouves)) + " appareil(s) trouvé(s)")

    return hotes_trouves


def scanner_ports(ip):
    print("")
    print("Scan des ports pour " + ip + " :")

    ports_ouverts = []

    for port in ports_a_tester:
        # on essaye de se connecter au port, si ca marche c'est que le port est ouvert
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.5)
        resultat = s.connect_ex((ip, port))
        s.close()

        if resultat == 0:
            # 0 = connexion reussi = port ouvert
            nom = noms_ports.get(port, "?")
            print("  -> port " + str(port) + " ouvert (" + nom + ")")
            ports_ouverts.append(port)

    if len(ports_ouverts) == 0:
        print("  -> aucun port ouvert trouvé")

    return ports_ouverts


# ---- programme principal ----

print("=== Mini scanner réseau ===")
print("")

liste_hotes = scanner_reseau()

# je demande a l'utilisateur si il veut scanner les ports en plus
# (parce que ca prend du temps en plus donc je force pas)
reponse_user = input("\nTu veux aussi scanner les ports de chaque appareil trouvé ? (o/n) : ")

if reponse_user.lower() == "o":
    for hote in liste_hotes:
        scanner_ports(hote)
else:
    print("Ok, pas de scan de ports, fin du programme")
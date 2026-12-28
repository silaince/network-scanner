import ipaddress
import subprocess
import csv
import os
from datetime import datetime
print("================================")
print("         NETWORK SCANNER")
print("================================")

print("\nNetwork Scanner Project")
print("Program baslatiliyor...")
ip_address = input("\nTaramak istediğiniz IP adresini giriniz: ").strip()
subnet_input = input("Subnet maskesini giriniz (örnek: 255.255.255.0): ").strip()

print("\nGirilen IP adresi:", ip_address)

valid_input = False

try:
    ip = ipaddress.IPv4Address(ip_address)

    network = ipaddress.IPv4Network(
        f"{ip}/{subnet_input}",
        strict=False
    )

    valid_input = True

    print("\nGirilen IP ve subnet bilgileri geçerlidir.")

    total_addresses = network.num_addresses

    print("\n========== NETWORK RANGE ==========")
    print("Toplam IP Adresi:", total_addresses)
    print("İlk IP Adresi:", network.network_address)
    print("Son IP Adresi:", network.broadcast_address)
    print("Network Address:", network.network_address)
    print("Subnet Mask:", network.netmask)
    print("CIDR:", network.prefixlen)

except ipaddress.AddressValueError:
    print("\nHATA: Geçersiz bir IPv4 adresi girdiniz!")

except ValueError:
    print("\nHATA: Geçersiz bir subnet maskesi girdiniz!")
def check_connection():

    print("\n========== CONNECTION TEST ==========")

    try:
        result = subprocess.run(
            ["ping", "-n", "1", "127.0.0.1"],
            capture_output=True,
            text=True,
            timeout=3
        )

        if result.returncode == 0:
            status = "Erişilebilir"
        else:
            status = "Erişilemiyor"

    except subprocess.TimeoutExpired:
        status = "Zaman aşımı"

    print("IP Adresi:", "127.0.0.1")
    print("Durum:", status)

    return status

def save_result(ip_address, status):

    file_path = os.path.join(
        os.path.dirname(__file__),
        "network_scan_results.csv"
    )

    file_exists = os.path.isfile(file_path)

    with open(file_path, "a", newline="", encoding="utf-8") as file:

        writer = csv.writer(file)

        if not file_exists:
            writer.writerow(["IP Address", "Status", "Date"])

        writer.writerow([
            ip_address,
            status,
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ])

    print("\nSonuç CSV dosyasına kaydedildi.")


if valid_input:
    connection_status = check_connection()
    save_result("127.0.0.1", connection_status)

import re

file = open("mailbox.txt", "r")
text = file.read()
file.close()

emails = re.findall(r'[\w.+-]+@[\w.-]+\.\w+', text)

domains = set()

for email in emails:
    domain = email.split("@")[1]
    domains.add(domain)

domains = sorted(domains)

file = open("output.txt", "w")

for domain in domains:
    file.write(domain + "\n")

file.close()

print("Done!")

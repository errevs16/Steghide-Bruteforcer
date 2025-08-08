import os
# make sure steghide is installed
print(r"""
  _________ __                .__    .__    .___       __________                __          _____                                 
 /   _____//  |_  ____   ____ |  |__ |__| __| _/____   \______   \_______ __ ___/  |_  _____/ ____\___________   ____  ___________ 
 \_____  \\   __\/ __ \ / ___\|  |  \|  |/ __ |/ __ \   |    |  _/\_  __ \  |  \   __\/ __ \   __\/  _ \_  __ \_/ ___\/ __ \_  __ \
 /        \|  | \  ___// /_/  >   Y  \  / /_/ \  ___/   |    |   \ |  | \/  |  /|  | \  ___/|  | (  <_> )  | \/\  \__\  ___/|  | \/
/_______  /|__|  \___  >___  /|___|  /__\____ |\___  >  |______  / |__|  |____/ |__|  \___  >__|  \____/|__|    \___  >___  >__|   
        \/           \/_____/      \/        \/    \/          \/                         \/                        \/    \/       
""")

stegofile = input("[+] Enter the path of the stegofile >>> ")
wordlist = input("[+] Enter the path of the wordlist >>>")
extractfile = input("[+] Enter a filename for the data to be extracted to >>>")
with open(wordlist, 'r', encoding='utf-8') as f:
	for line in f:
		password = line.strip()
		os.system(f'steghide extract -sf {stegofile} -p {password} -xf {extractfile}')


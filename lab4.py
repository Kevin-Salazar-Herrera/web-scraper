import requests
from bs4 import BeautifulSoup
import os
import socket
import time
import sys
from datetime import datetime
import ipaddress


BANNER = r'''



%%%######%%%%%
%#******##################
**+++++++******************##*#
*****+==++++++***++**++**+******###
#*%#*#*#*+++#=++*+*****+******+*##%###
***+*%* #*#**%**********+***##**#*#####
****+*+=**%++**+****# ***#****###%%%**#%  
####++++++#++++==+*+**##*+**=++*%##+###*  
*#*##*++*#%     ***+#%#%#+*=+        %%%#
**####%             ##=**+++           %%#%
%% *%%              %*%*%# #%             %%
#+#%%                **+*#%                 
#*+                 *%    #                 
 %*##                +%      % %              %%
 #***#%           %* *       %%%%             #%
 #*#++*%     ##+++##*#        # %##*%        *%%
 #####*==*%# *** %##*           %%#*#%%%###*#*% 
 %#*#+++*%**   ##%% %        %%%%%      %%#*###%
 #++##+#* # #       %     % %%#*%% #    % %     
*#*%%#%%    #% % %+ %#    %#  %+ %%     %% %%%  %
%   ##%  % %    **#%%%#+*+%%+###**## %      %# %%   
%  +    %%  %%#%  % *%%*+**#+=###* %%%   %     %     
* #=%   %        %%%##*+=+* *++** ## %               
# -+    %+     %%%%+#+=++*#%#+*# # %%                
#%-% %##%*      %##++%%%%         %#                 
*+*  ##%*%      # ##++ +-+*%=#  %%                  
#* +=##%%*       +=#++ *+%  #   +  #                
=+*+%#%%*%                                       
#*# %%%##                                      
##%###                                   
##*%#*                                   
##*%*#*                                     
%#####*%                                 
    %#*#*%+                           %%#       
  %%#%###*%%+#%                 %# %%%     
%#%#*#++  #+***%            **    %  
 #%#**%**#  %# # % %% + #%%*         
#%***##*#%##                     
%##****### % % # %             
 %##***%#%**+**####           %%%
                 %*+*+#*#++*####%     % %%%%%              
    ###*=+=+*##%#%%    ##    
    %%%%%*%  %#%##%#%      




 __  ___ __   __  ______    _____ __  ___
|  |/  /|  \ |  |/      \ /  ____|  |/  /
|  '  / |   \|  |  /  \  |  |    |  '  /  
|  .  \ |  |\   |  \  /  |  |____|  .  \  
|__|\__\|__| \__|\ ____ / \______|__|\__\
 __  ___ __   __  ______    _____ __  ___
|  |/  /|  \ |  |/      \ /  ____|  |/  /
|  '  / |   \|  |  /  \  |  |    |  '  /  
|  .  \ |  |\   |  \  /  |  |____|  .  \  
|__|\__\|__| \__|\ ____ / \______|__|\__\
	    		
	    		                          


PCAP file sniffer 1.1
	   
	    

'''

os.system("clear")


print('\n')
print('\n')

terminal_width = os.get_terminal_size().columns

for line in BANNER.strip().split('\n'):
	time.sleep(0.05)
	print(line.center(terminal_width)) 
		

print('\n')

date = datetime.now()

print("System reporting functional as of: ")
print(date)

print('\n')







#os.system("mkdir pages")


while True:

	HOST = str(input("Please enter the server IP address: "))
	
	try:
		ipaddress.ip_address(HOST)
		break
		
	except ValueError:
		print("Not a valid ip address, please try again")

while True:

	PORT = input("Please enter a port number to use to connect: ")
	
	try:
		
		PORTY = int(PORT)
		
		if PORTY >= 1 and PORTY <=65535:
			PORT = PORTY
			break
		else:
			print("Unfortunately that is not a valid port. The port must range from 1 to 65535, please try again")
			
	except ValueError:
		print("Invalid port. Please enter an actual number")

os.system("echo end > end.txt")

closeFileName = "end.txt"

def getAllLinks(url):
	
	try:
		response = requests.get(url, timeout = 15)
		
	except requests.RequestException as e:
		print(f"Error getting the url {url}: {e}")
		return []
	
	
	try:
		soup = BeautifulSoup(response.text, 'html.parser')
		
	except Exception as e:
		print(f"Error getting the html from {url}: {e}")
		return []
	
	links = []
	
	for a_tag in soup.find_all('a', href=True):
		href = a_tag['href']
		links.append(href)
	return links
			


def scrape():
	#url = "http://192.168.56.9:80/"
	url = str(input("Please enter a url to use (NOTE: Please enter in format \'http://192.168.56.9:80/\' this includes the slash at the end (very crucial)): "))
	all_links = getAllLinks(url)
	
	for pagers in all_links:
	
		site = str(url + pagers)
		
		try: 
			response = requests.get(str(url + pagers), timeout = 15)
			response.raise_for_status()
			
		except requests.RequestException as e:
			print(f"There was an error getting {site}: {e}")
			continue
				
				
		try:
			
			soup = BeautifulSoup(response.text, 'html.parser')
			
		except Exception as e:
			print(f"There was an error parsing {site}: {e}")
			continue
		
		#folder = "pages/"
		fileName = pagers
		
		#folderLink = folder+pagers
		folderLink = pagers
		
		with open(folderLink, 'w') as htmlSendOver:
			htmlSendOver.write(str(soup))
			fileContents = str(soup)
			
		try:
				
			with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as pageSend:
				pageSend.connect((HOST, PORT))
				pageSend.sendall((folderLink).encode("utf-8"))
				print(f"sending file: {folderLink}")
				
			with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as pageSend:
				pageSend.connect((HOST, PORT))
				pageSend.sendall(fileContents.encode("utf-8"))
				
		except Exception as e:
			print(f"There was an error connecting: {e}")
			continue
			
			

				
			
	try: 
		
		with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as pageSend:
			pageSend.connect((HOST, PORT))
			pageSend.sendall(closeFileName.encode())
			print("Sending close signal")
			
	except Exception as e:
		print(f"There was an error connecting: {e}")
		
		
		


	
scrape()

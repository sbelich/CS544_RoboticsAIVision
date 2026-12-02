# 1. Update packages and install prerequisites
sudo apt-get update && sudo apt-get install -y wget apt-transport-https software-properties-common

# 2. Download and register Microsoft's repository keys
source /etc/os-release
wget -q "https://microsoft.com"
sudo dpkg -i packages-microsoft-prod.deb
rm packages-microsoft-prod.deb

# 3. Install PowerShell
sudo apt-get update && sudo apt-get install -y powershell


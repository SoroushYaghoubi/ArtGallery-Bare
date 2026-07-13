writing this website ignoring all the f***ing standards
the whole directory will be flat
will try to replace libraries later with my own


# notes that arent obvious by looking at the souce code
this folder is created to be synced via openssh via sftp 
so cina can just upload whatever using some sftp client.
```bash
sudo mkdir -p /srv/cina/uploads
sudo chown root:root /srv/cina
sudo chmod 755 /srv/cina
sudo chown dad:dad /srv/cina/uploads
sudo usermod -d /srv/cina dad
```
and the ssh config like so:
```
Match User dad
    ChrootDirectory /srv/cina
    ForceCommand internal-sftp
    AllowTcpForwarding no
    X11Forwarding no
```
'''
Name: Shrey J. Mevawala
Roll No: 25110201
Discipline: AI
'''


import argparse
import os
import struct
import base64

record_format = "20s20s" 
record_size = struct.calcsize(record_format)

def write_user(userid, userpwd, filename="PassMgr.txt"):
    encoded_pwd = base64.b64encode(userpwd.encode("utf-8"))
    if os.path.exists("PassMgr.txt"): 
        with open(filename, "ab") as f:
            record = struct.pack(record_format,
                                userid.encode("utf-8"),
                                encoded_pwd)
            f.write(record)
    else:
        with open(filename, "xb") as f:            
            record = struct.pack(record_format,
                                userid.encode("utf-8"),
                                encoded_pwd)
            f.write(record)

def read_User(param, Id=""):
    with open("PassMgr.txt", "rb") as f:
            while True:
                bytes_data = f.read(record_size)
                
                if not bytes_data:
                    break

                userid, encoded_pwd = struct.unpack(record_format, bytes_data)
                # print(userid+"  "+Id)
                if param == "g" and userid.decode("utf-8").strip('\x00') == Id:
                    userpwd=base64.b64decode(encoded_pwd).decode("utf-8")
                    print("UserID:", userid.decode("utf-8").strip('\x00'),
                        "Password:", userpwd)    
                    break

                elif  param == "l":
                    userpwd=base64.b64decode(encoded_pwd).decode("utf-8")
                    print("UserID:", userid.decode("utf-8").strip('\x00'),
                        "Password:", userpwd)        

def main():
    parser = argparse.ArgumentParser()

    parser.add_argument("-g", "--get", action="store_true",help="Get The Selected UserId")
    parser.add_argument("-l", "--list", action="store_true",help="List Out UserId and Password")
    parser.add_argument("-a", "--add", action="store_true",help="Add The UserId and Password")
    parser.add_argument("UserId",nargs="?", default="xyz",help="Get The UserId")
    parser.add_argument("Pwd",nargs="?", default="pqr",help="Get The Password")

    args = parser.parse_args()

    #print (args.get)


    UserId=args.UserId
    UserPwd=args.Pwd


    if args.get:
        read_User("g", UserId)

    elif args.add:
        write_user(UserId, UserPwd)

    elif args.list:        
       read_User("l")
                
    else:
        print ("No arguments")

main()
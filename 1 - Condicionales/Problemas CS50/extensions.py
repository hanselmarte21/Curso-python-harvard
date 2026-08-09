Name_archive= input("Ingrese el nombre del archivo: ").lower() .strip()

if Name_archive.endswith(".gif"):
    print("image/gif")

elif Name_archive.endswith(".jpg"):
    print("image/jpeg")

elif Name_archive.endswith(".jpeg"):
    print("image/jpeg")

elif Name_archive.endswith(".png"):
    print("image/png")

elif Name_archive.endswith(".pdf"):
    print("application/pdf")

elif Name_archive.endswith(".txt"):
    print("text/plain")

elif Name_archive.endswith(".zip"):
    print("application/zip")

else:
    print ("application/octet-stream")

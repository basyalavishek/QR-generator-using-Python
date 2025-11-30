import qrcode

data = input("Enter the text or url to encode in the QR code: ").strip() # strip() removes leading/trailing whitespace

filename = input("Enter the filename to save the QR code image (e.g., 'qrcode.png'): ").strip()

qr = qrcode.QRCode(box_size=10, border=4)

qr.add_data(data) # add_data() method to add the data to be encoded in the QR code

image = qr.make_image(fill_color="black", back_color="white") # make_image() method to generate the QR code image    

image.save(filename) # save() method to save the image to a file

print(f"QR code saved as {filename}")
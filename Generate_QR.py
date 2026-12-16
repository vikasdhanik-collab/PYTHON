#We will use this code to generate a QR code for Google Pay using UPI ID, name, message, and merchant code provided by the user.
import qrcode

#taking upi id from user
upi_id = input("Enter your UPI ID: ")
name = input("Enter your name: ")
message = input("Enter your message: ")
merchant_code = input("Enter your merchant code: ")

#upi://pay?pa=UPI_ID&pn=NAME&am=Amount&cu=CURRENCY&tn=MESSAGE

google_pay_url = f"upi://pay?pa={upi_id}&pn={name}&mc={merchant_code}&tn={message}"

#generating qr code
google_pay_qr = qrcode.make(google_pay_url)

#saving qr code as image
google_pay_qr.save("google_pay_qr.png")

#displaying qr code
google_pay_qr.show()

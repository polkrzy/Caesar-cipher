def enter_message():
	user_message = input("Type your message: ")
	return user_message

def enter_shift():
	return abs(int(input("Type the shift number: ")))

def encode(message, shift_number):
	encode_word = ""
	for letter in message:
		encode_word += chr((ord(letter)-97+shift_number)%26+97)
	return encode_word

def finish_cipher():
	choice = input("Do tou want to end cipher? Pres 'y' to exit or 'n' to continue: ").lower()
	if choice == 'y':
		return False

to_continue = True
while to_continue:
	choose = input("Type 'encode' to encrypt, type 'decode' to decrypt: ")
	if choose == "encode":
		user_message = enter_message()
		user_shift_number = enter_shift()
		result = encode(user_message, user_shift_number)
		print("Encoded message:", result)
		to_continue = finish_cipher()

	elif choose == "decode":
		user_message = enter_message()
		user_shift_number = -1*enter_shift()
		result = encode(user_message, user_shift_number)
		print("Decoded message:", result)
		to_continue = finish_cipher()

	else:
		print("Enter a correct choice: ")

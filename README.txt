BASIC USE:

Once the program starts running it runs indefinitely. All input and output is done through the terminal. It first ask for either an
admin login or a user login. Once either 'a' for admin or 'u' for user in input into the terminal, it will ask for the corrisponding 
username, then for the corrisponding password. Once all input is done it checks to see if there is a username and password pair equal
to the input. There are seperate dictionaries for the admin login info and user login info. If the username and password are incorrect,
an error message is displayed. If they are correct and it is an admin user, admin and user message are printed. if they are correct 
and it is a normal user, then only the user messages are displayed.
-----------------------------------------------------------------------------------------------------------------------------------------
CIA CONFORMITY:

Confidentiality is enforced by the login proccedure and requiring a correct username and password.

Integrity is maintained by the fact that no one, not even admins, can change the messages and they will always be displayed correctly.

Availability is kept with the fact that the login information can't be changed to block users out.
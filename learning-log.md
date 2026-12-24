# Learning AI and Business automation using Python

This journey is meant to take me from beginner to experienced Python developer and hopefully even become something successful. The idea for this journey is simple - start from Python basics and move to advanced topics like AI, automation, etc.

The goal is to develop skills enough to build automation tools for local businesses and earn income from these tools and projects.

And I believe that if I document this, then I would be more motivated to keep going building projects and better understanding my own journey. I will be honest - I have no idea what will I do with this document after I am done. Maybe I will make it public and available for others. Maybe I will keep it private. I guess we will see.

So this journey is made using AI. It is split into chapters. Each chapter has things to learn and projects to build. And I will try to explain each project - the idea of the project and what am I doing to build the project.

## Chapter 1: Python Basics

I have learned basics of python programming. Altough it wasn't too difficult because these are the same for most programming languages. This includes basics like variables, conditionals, loops, lists, etc. And I guess these are the most fundamental of any programming languages.

I guess for now most difficult for me was the file handling as I haven't worked with files previously with python programming language. This means the file handling in general, not data reading from files. I have not touched that topic yet, that is still to come. One more thing which I struggle with the most is consistency. For example one day I am pretty motivated to write some code, then I write maybe for few minutes or few lines, and then my motivation disappears and I could say that it disappears for multiple days, if not for a whole week. In my opinion if I fix the consistency issue then I could learn python pretty quickly and start actually producing value to companies.

Now moving on to projects. I have already built the first three projects so they may not be as descriptive since I do not remember perfectly what was my idea for using the tools I used. But starting with the 4th project it will be descriptive - with criteria, the reasoning for using the tools I used, etc.

### Project 1: CLI Expense Tracker

The idea was very simple. Use lists to store the expenses and user can manipulate with this array by adding/removing or editing expenses. At first I thought that good idea would be to use a dictionary, but then I had some issue with it, i don't remember it exactly but I think it was something to do with calculating total expenses. And then I simply switched to using singular list of objects like so: 
```
[{expense_name, amount}] 
```
and this way I could calculate total expense amount.

At first the code was very singular and it repeated itself a lot, for example viewing the list of expenses before adding or removing expense. So I built 4 functions at first - viewing expenses, adding expenses, removing expenses, updating expenses. And after a while I decided to add the 5th function - calculating total expenses. I realize that theoretically this is a small project and I could have gone without but I want to practice writing clean code so I tried to build this as a senior developer.

The most difficult things for me were working with arrays, especially the update function.

### Project 2: File Organizer

At first this project scared me a little and it took some time to start working this project. The idea of working with files sounded a bit advanced to me, and I have no idea why. Because when I started building this it went pretty smoothly and almost with no issues.

The idea of the project is that it organizes files from a directory into multiple directories. I feel like this is the project where AI would thrive but since that is little beyond my skills I simply organized files based on extensions, for example jpg, png files goes into Images directory and so on. And I do realize that there are too much extensions, so I just used most commonly used extensions. The workflow of this project is following: the program runs through the directory and all of its files, after that it checks the extension. Let's say that the extension is .mov and then the program checks whether the directory for this extension exists and creates it if it doesn't exist. And then after that the file simply gets moved to the directory. And the directory deciding was based on the list of extensions hard-coded into a list. I believe that for learning purposes it is fine. And even if the extension found didn't exist in the list, then it would simply be moved to miscellaneous directory. And the found directories that were inside the to-organize directory were simply skipped.

The most difficult thing for me I guess were working with modules that needed to be imported and reading through the documentation and finding the needed function for my situation. This wasn't impossible but comparing to simply writing basic python code this were a little more complex.

### Project 3: API Data Collector

This was pretty confusing as I didn't know what it meant, so I figured it meant simply get the data from third-party api and then handle it. This was pretty easy as it should be. For this project I also created virtual environment and learned about pip and packages, because I needed to install `requests` packages to get the data from the API. After that I simply chose the weather API and defined the base URL and then using that URL I requested weather data in Riga and then displayed it in the CLI.

The issue I faced with this is finding out what was inside the response and then how can I process that response and show it to the user. For example showing temperature went something like this:
```
# Get the data
r = requests.get(api_url)
temp = r.json()[0]['temp']

# Then show it to the user
print(f"Current temperature: {temp} degrees celsius")

```
It is not too complicated but compared to everything else in this project this was the most complicated issue I faced.

### Project 4: CSV/JSON Data Processing Tool

Now we are all caught up and I haven't started this project yet and I figure that maybe documenting as I go through this project would be helpful for me.

This project will be the project where I start using version control using `git`. I probably will set the repo to be all python learning projects and call it something like python-lab. For the first 3 project singular file was enough, but moving on I will create subfolders for multiple file usage.

**Criteria for the project**

I think before building this project is a good idea to set up the criteria for this project.
1. Using environment variables, user should enter password (defined in the environment file) to see the data. User gets 3 attempts to enter the password. If 3 times entered incorrectly then the program exits.
2. The program takes a CSV or JSON file as an input.
3. Let's say the data is about weekly finances (income and expenses) throughout the year, so ideally 52 records. There can be missing data or data which is not correctly formatted, for example some string where it should be number.
4. Program prints the overview of the file for user (e.g. 52 records processed, 43 records successfully processed) And output the reason for failed records (missing or invalid format). Program automatically groups the data into months (4 weeks = 1 month) and outputs it to user.
5. After the program has printed out the monthly overview user is given the choices (should be available from different file):
    - Exit the program.
    - Calculate total money from the file.
    - Calculate total money from user-chosen period (e.g. week 10 - week 48).
    - Show weekly view of the finances.
6. While building this project use `git` for version control with descriptive commits and multiple branches.
7. Write at least 5 tests for this program.

**Building the project**

Before actually building anything let's initialize the repository with `git`

Now I have initialized the repository or for short repo, and we can start building.

After the criteria is written we can start building it. I probably won't go into too much detail but I will try to explain what am I doing and why am I doing it.

This project will be inside a seperate directory as it will consist of multiple files.

The first step probably should be getting the CSV/JSON file and read its contents. Theoretically I could hard-code the file, but I will get the file from command line when starting the program. Ideally something like this:
```
py csv-json-tool.py data.csv
```
This way the program is more dynamic and can work with different files and I wouldn't need to change the code too much. 

I have built a program which takes a path command argument, then it checks if it is a valid CSV file. And after that it reads the file. The CSV file I will be using is AI generated with some of the fields missing or incorrectly formatted as I want to practice working with incorrect or missing data.

And I feel like this is a good time for a commit to `git` repo:
```
git add .
git commit -m "Program can read CSV file from command argument"
```

After this I added authentication if it can be called that. Basically it asks user for a password 3 times using a `for` loop and then compares it to the password defined in the `.env` file. For this I needed to install and import a `dotenv` package. And then again time for a commit.

Next I grouped the weeks by months. And this wasn't as easy as it sounds, because there are 52 weeks in a year, and if I take 4 weeks per month then it would turn out to 13 months which obviously is not true. So in the end I decided to consider that 4 months will have an extra week, which still is false, but I think this is better than having 13 months.

Speaking practically I created dictionary with months as keys and empty lists as values. After that I created a list for weeks per month. And then I checked for missing data in the amounts or if there are 0 misplaced with O. If there were any of these then I simply changed the amount to be 0, which possibly can lead to incorrect data, but we will see past that as this is a learning project. And then simply speaking I went through the lines in from the CSV file and then added them to the respective month - first 5 lines to January, next 4 to February and so on.

After they were added I coded a small output test to see if it is working correctly. The test simply prints out all amounts of incomes or expenses and then calculates the total and prints that out too. I calculated manually and the program worked as expected. 

For me this was quite difficult as it introduced a lot of work with lists and dictionaries which I struggle with as there are a lot of methods which I am not aware of. So this is something I have to improve.

But anyway, it is time for a commit again.

Next I decided to work on the overview of the processing. To show successfully processed rows - everything was correctly formatted and no data was missing. And also show how many rows failed to process. Currently it checks only the `amount` from the CSV.

I will commit this small change even it is not completely finished. I figure that I will upgrade this as I keep building this project.

Next up is what sounds like a simple feature - calculate the total for the whole year. This will probably be a function inside the `utils.py` file. 

Most of the function came from the already existing test that I was using before. I just had to change to check the casing too and ignore if the type is missing since that can drastically affect the data. And the program lets the user know that the type was missing for a specific week.

After the total for the year I decided to change how the monthly overview was shown. Instead of showing data for each week, which I guess sounds more like a weekly overview, I now show total calculated for each month and print it out. It simply sums the weekly amounts taking the type into consideration and then it prints out the type and the total amount.

Now that the program has multiple functionalities, I decided to build the menu to keep the CLI relatively cleaned up. This was done by making a new function `display_menu` which prints out the menu and then asks for user input and then it simply returns that input. And then in the `main.py` file it takes the user input and runs through the `match` statement. Currently it has 3 options - calculate total year amount, print the monthly overview and exit. But based on the defined requirements it will have 2 more options - showing the weekly view and calculating the money for user-chosen period.

Also the file itself has more fields like category, payment_method and description, but I haven't figured out if I am going to be using those. Maybe I will use categories field which could show money spent or earned by category. But this will be for a later time to decide.

As for now I will make a commit to repository.

Next up which was quite easy was the weekly view. Since in the file each row already was meant a week, then I simply printed out each row. But I added a month name too for better reading. I also decided to display the week number, type, amount and category since it was already there.

And for user to be able to access this feature, I added it to the menu.

Now it is time for another commit.

Personally I thought it would take me much longer time to make the last feature - user defined period calculations, but it didn't take me long at all. And I believe that this project is now done. 

I simply asked the user input for starting and the ending period, and then compared the weeks against it and showed only those who were inside the defined period, the rest of the weeks I simply skipped.

And it is commit time again.

Since this feature wasn't in the requirements then I created a seperate branch for it in case I couldn't be able to finish it. The feature I am talking about is show finances grouped by category.

But I was able to finish it. I created an empty dictionary with the category as a key and empty list as value. Then I went through the records and checked if the category doesn't exist and if not then added to the dictionary. And then I added all the amounts to the list for the respective category. And finally I looped through the made dictionary and calculated the finances for each category. And for the user to be able to use this feature I added it to the menu. 

After verifying that everything works as it is supposed to work, I can make a commit and then merge the branches.

I didn't think it would be that easy, but now this program also supports JSON format. Probably it helped that the format was similar to the CSV, where each row was the same as each object in the JSON format. 

To achieve this I simply moved the already existing code which prepared the CSV file to `utils.py` file and defined a function which takes a file and the file extension as arguments. And then simply loads data based on the extension. And then the logic for preparing the data remained the same for both - CSV and JSON files.

I wanted to do a seperate git branch for this too, but I forgot. But I believe that I will have plenty of opportunities to work with branches, so for now a simple commit to the main branch.

And finally I have written the tests for this program. This took some figuring out but in the end I managed to write 5 tests. I realize that there probably is much better way to write the tests I wrote but this was an intro to software testing using pytest and I am glad that I am a bit more familiar with this now.

Also I realized that I haven't added the files I used for data in this project. Now they should be added to the project.

And with this I can finish this project and this was the final project of the chapter 1 of this roadmap. I can say that I am quite comfortable with python basics and can build simple CLI programs. Of course I could spend more time in this chapter but I believe that these basics will be used over and over. After making the last commit for this project I will be moving on to chapter 2.

## Chapter 2: APIs, Webhooks & Internet Systems

The theory of this chapter is mostly clear to me. I would have to learn or establish things like API keys, Bearer tokens, OAuth 2.0 and JWT concepts, webhooks, payload validation, signatures, retries, idempotency, pagination, rate limits, API errors, API documentation. These things aren't unfamiliar, but I don't understand them perfectly.

And the project also sounds quite confusing to me. It looks like it should be built by using some kind of web framework, but I don't see the place for web framework in this roadmap.

After consulting with AI, I think I understand know. I will have to simulate the lead by using a JSON file. Then I validate it, clean it, transform it if required and then I save it to a CSV file. And after it has been saved I send a notification, but in this case I will probably just simulate it.

But I just have to figure out how to connect the theoretical things with this project.

I probably won't be needing any of the security tokens for this projects so I will simply study and understand the concepts of that. But maybe I could integrate some sort of check for security - maybe a kind of password which is given when user authenticates, but I am not sure yet.

Here is what I am thinking so far... I will create a JSON file to simulate the lead. Then I will validate it and prepare it for storing. To store this lead I will create a CSV file and append each lead to that. And once the lead is successfuly added to the CSV, a webhook will be triggered which will send the notification, that a new lead has appeared.

But I still have no idea how would I use the signatures, retries, rate limits, API errors/documentation. Maybe I will figure that out as I start building the project.

So here is everything I will learn and use in the project most likely:
- HTTP requests and responses
- GET/POST request methods
- Headers, body, status codes
- Webhooks, payload validation, retries, idempotency (every identical request produces the same result)
- API errors and API documentation.

### Project: Business Lead Intake System

It is time to start building again. To start, I simply made 3 lead JSON files, example:
```json
 {
  "name": "Alex Johnson",
  "email": "alex@example.com",
  "company": "Johnson Plumbing",
  "service": "Website automation",
  "message": "I want to automate customer inquiries."
}
```
Then I read from this JSON file and create, if it doesn't exist already, a CSV file where all leads will be stored, and store the data inside the CSV file. This will be the base code which will be upgraded into a fully working system.

I just wanted to code a small version which I know works correctly.

Small update: I added a `validator.py` which will validate the JSON file before writing it to the CSV file. Later on this validator most likely will also validate the webhook before sending it.

And then I created an invalid lead file `lead-invalid.json` where I tried all possibilites where the validation should fail and it worked successfully.

Now I have worked on the webhook and I believe that it is working properly now. The tought at first was to create a new web server using python and then handle the request using probably something like FastAPI, but that will be learned at a later chapter, so I used already existing Laravel projects I had and defined a new route there.

For the webhook I created a new file `webhook.py` and in there a function `trigger_webhook` which tells the user that the webhook has been triggered and then it sends a post request to the Laravel project and it also sends over the data - event, which in this case it is `lead.created` and also the lead itself. This function gets called right after adding the lead to the leads CSV file.

And probably this will be it for the webhook. I just wanted to see and understand how the webhook worked and I think that I do now. Of course this webhook doesn't do anything useful, but the idea is that it can do something like sending the notification, but I didn't want to do that using Laravel, that is why I am calling this done.

I did a code review with AI and it found quite a few issues with my code. Some might be critical to the functionality of the app. So I decided to build a new project. It still will involve webhooks, requests, etc., but this time I will spend more time on it and making sure it is secure and it also handles errors. At least that is the plan.

### Project: Business Order Status Webhook System

The project I will be building is Business Order Status Webhook System. The idea was generated by AI and it simply allows user to change the status of an order and then the product detects that change has been made and then the webhook gets triggered. I still probably will use the already existing Laravel project.

Also I organized the repository a bit. Now each chapter is sorted into its own seperate directory. I am still not sure what to do with this `learning-log.md` file... Should I also seperate it into the overall which will be located in the root of repository, and then each chapter gets its own learning log. Or should I simply leave it as is. For now I will leave it as it is and I will think about that.

Going back to the project, let's define the core functionality, let's plan where each functionality will be located at and what will the structure of the project look like.

The structure I am thinking something like this:
+ business-order-status-system
    + main.py
    + utils.py
    + webhook.py
    + orders.json

And it looks like that is it. `main.py` will be responsible for displaying the UI in the CLI and calling the required functions from `utils.py` or `webhook.py`. `utils.py` will have the utility functions like `show_current_status()`, `change_order_status()`. `webhook.py` will be responsible for sending the webhook to the Laravel endpoint. And finally the `orders.json` file will store the orders.

I have written a starter program without webhooks for now. Currently it simply reads the JSON file and allows the user to change the status. Later on I will add more error handling and webhook itself as currently it only checks if given file exists and if it is a JSON file.

I have added error handling for the current version of the program. It now checks whether the orders have any missing values. When selecting order user must input a valid ID from the available orders, otherwise the program catches that. And same thing is for the update function. It has to be a valid integer input. And also if the selected status is the same as already existing one then it simply exits, as there is no reason to update the file. And I am not aware of what type of errors could occur while updating the JSON file, I just handled it as a general Exception. All this was inside the `utils.py` file.

And in the `main.py` file I first of all check if the file is provided. After that I check if the file was read successfully, if not, then it simply quits with message. This could happen if any values was missing and the `read_orders()` function returned failure. But if successful then it puts it in the variable which is used for other functions. And if the user entered invalid ID for order then it simply prints that program failed to select an order and exits. But if it was successful then it moves on to status changing, where the function `change_order_status()` returns an object with keys `success`, `changed`, `message`. As you can probably guess the order file only gets updated if `success = True` and `changed = True`, otherwise nothing happens. And if nothing gets returned then that gets handled also simply by printing out a message.

And finally which I think is the most important part of this project is the webhook itself. This time it has retry system made by using a simple `for` loop. Also it has a signature made using modules `hmac` and `hashlib`. I am using `sha256` encoding. From what I gathered I encoded the secret key and the payload to bytes. And then the Laravel project had the same secret key and then it built a hash and then compared it with the hash generated in the python project. And if these hashes were the same then everything worked properly and only then it returned that webhook was successful.

## Chapter 3: SQL & PostgreSQL

The chapter 2 of AI automation roadmap has been finished and now it is time to move on to the chapter 3 - databases, SQL - specifically PostgreSQL.

I already have studied the theory - the basics I learned in university I only reviewed, but the concepts that I had to study more in-depth were normalization, indexes, common table expressions (CTEs), window functions and transactions. These are fairly complicated things, so I will revise them as I keep building projects that uses databases.

### Project: Lead Management System

So now it is time for the project of the chapter 3. This project is similar to the Business Lead Intake System, only this time the leads will be stored inside a database instead of CSV file. And user will be able to do CRUD operations - create, read, update, delete.

First things first I will create an empty database and then connect to it with Python. For this I will probably use `.env` file to store the database credentials. And then the connection will be made inside `database.py` file to keep thing organized.

The database is created and the connection has been made. I created the database using GUI tool `pgAdmin 4`. I also created a separate database user that can access only this database for security reasons. And then I defined the connect function inside the `database.py` file and called it from the `main.py`.

And to test if the connection works I executed this query:
```sql
SELECT version();
```
and it returned:
```
[('PostgreSQL 18.6 on x86_64-windows, compiled by msvc-19.44.35229, 64-bit',)]
``` 
so I can verify that the connection indeed was successful.

I have implemented 2 features - you can get all leads from the database, and you can create a new lead.

I have created a `menu.py` file which prints out the menu and gets user input from it and returns it. Also I created a `leads.py` file where all the CRUD operations will live as a separate functions. 

Also I read that I should close the cursor and database connection when I stop working with it so I added a `disconnect(connection, cursor)` function which does exactly that - closes the cursor and the database connection.

After some work I have added update and delete functionalities as well. Now the program has available all CRUD operations. For now this is the base we will work on. I want to implement features like sorting by id or date (for this I would need time as well as it is not showing currently), search function that allows to search by lead name, customer name. These features most likely will be added on the next commits. And also I need to think about the error handling which I have not implemented, e.g. database connection failure, query failure, etc.

I have added the sorting functionality. You can sort by all fields in ascending or descending order. This wasn't as easy as it sounds, because first I tried to parameterize queries like so:
```python
cursor.execute(query, (parameters))
```
but this didn't work because in the parameters were defined strings with the quotes and quotes were inserted in the query too and that broke the query. So the solution was to use the `sql` module from `psycopg2`. I created the query in a variable with following structure:
```sql
query = sql.SQL('query {} {}').format(parameters)
```
This way I define where the parameters should go and then I provide the parameters themselves. And I guess the format() removes the quotes, because this way it worked successfully.

It turns out that the example above is not safe and vulnerable to SQL injections so that had to change, because `sql.SQL(query)` doesn't do any type of validation or escaping. I had to basically combine both examples to something like this:
```sql
query = sql.SQL('query {} %s').format(parameters) -- pass safely handled identifiers
cursor.execute(query, (parameters)) -- pass the untrusted values here
```
I changed the `view_sorted()` function and considered this when I created the `search()` function, which I successfully created and took some time because the search query was different for the ID and the date fields. I decided to use the if..elif..else statement to check which field was selected and then the query gets built accordingly.

I have added error handling for this project. It handles database connection failure, correct value types should be entered in the menu, handles failed attempts to find non-existing attempt, if something is not found, then the program does not crash. And with this the project should be complete more or less. Of course there are many ways this project could be better, but for learning experience I think it is enough as I learned how to work with database using python.

I will now commit this and then do a code review with AI.

AI found some issues and bugs in my code. The issues found and fixed:
- Database connection string was printed out to terminal. Credentials were not validated. Switched to keyword credentials instead of string. Add error handling for database connection failures.
- Added validation for empty fields when creating leads. Prevented the application from inserting incomplete records. Added validation for user-provided lead IDs. Checked whether a lead exists before updating or deleting it. Added confirmation before deleting a record. Improved error handling around INSERT, UPDATE, DELETE and SELECT operations.
- SQL injection prevention
- removed redundant try..except blocks.
- proper transaction handling.

## Chapter 4: n8n & Workflow automation

It has been a few days since my last commit. But that is because I was setting up and learning n8n automation which is the next chapter in the AI Automation Roadmap. And after doing some research I can say, that n8n is a pretty powerful tool. It is possible to automate pretty much anything. I played around a bit and built my first workflow - it takes input from form, appends it to spreadsheet and then sends an email. And I have to say the feeling was pretty amazing when I saw that email.

And setting up n8n itself was quite simple. All I had to do was run:
```sh
npm install -g n8n
```
And then run the n8n instance with:
```sh
n8n
```
Then wait for a moment and the n8n is ready for use in the browser. But a bit more complex was to set up the credentials which allows to use the API which allows to do all of the automation. But after some time I have it working.

For now I have the n8n running only locally, but in the later chapters when I will learn Docker, I will be able to dockerize the n8n and host it on the VPS I rent.

### Project 1: Automated Lead Management System

And for the project of this chapter, I have to create automated lead system. The idea I currently have is quite simple. It is going to be similar to the project of chapter 3. But this time I will focus more on n8n. Only thing that python will handle is take user input for the lead and then send an webhook to n8n where most of the flow will be automated. It will take the lead info and insert it into PostgreSQL database and then send a notification to my phone - most likely Telegram.

The complete workflow could look something like this:
#### Python
1. The user submits the lead from the CLI.
2. The lead gets validated and unique ID gets generated and the lead gets formatted as JSON. 
#### n8n
3. The lead gets sent to the n8n automated workflow via webhook.
4. Then the lead gets compared to existing leads to check for duplicates.
5. After every check is completed and no issues are found, then the lead gets inserted into database
6. When insertion was successful, I get notified via Telegram or email, that new lead has appeared.

So we need to come up with some validation rules before starting to build the project.

#### Required customer fields
- Name: 2–50 characters.
- Email: Valid format.
- Phone: Valid basic format.
- Service: Must match an allowed service.
- Message: 5–2,000 characters.
#### Required metadata
- Lead ID: Valid UUID v4.
- Created timestamp: Valid ISO 8601 timestamp.
#### Duplicate handling
- Existing UUID: Reject duplicate submission.
- Different UUID with same email: Accept.
- Different UUID with same phone: Accept.
- Same customer submitting different services: Accept.
#### Workflow rules
- Invalid payload: Stop processing.
- Valid payload: Check UUID against PostgreSQL.
- New lead: Insert into PostgreSQL.
- Successful insertion: Trigger Telegram/Email notification.
- Failed insertion: Do not send success notification.
- Failed notification: Keep lead stored and allow notification retry.
- Repeated request: Never create a second record for the same UUID.

I have built the project which once again was not too difficult. It resulted into 2 files - `main.py` and `validator.py`. I decided to do it like this since most of the lifting was happening inside the n8n. 

The `main.py` file is responsible for taking the user input, calling the `validator.py` file to validate the input, id generation using `uuid` module, and then creating the JSON payload and making a POST request to n8n webhook which triggers the workflow.

And inside the `validator.py` file the validation happens. It checks whether the required fields are present, then it checks the length of the fields. And if something is wrong then `False` gets returned from the validator and the `main.py` doesn't trigger the POST request.

And inside the n8n it first checks the PostgreSQL database to see if a lead with the id doesn't already exist. And if it exists then it stops the workflow. But if it doesn't then it inserts the lead in the database table with following fields - id_lead, name, email, phone, service, message, and created_at. The only nullable field is message. And after it has been inserted it sends an email that a new lead has been generated. And that is it. 
(Post project comment) - I actually don't know why I called it Automated Lead Management System since you can't manage the leads, you can only add them. I guess more suited name would be Automated Lead Pipeline System.

### Project 2: Automated Order Management & Fulfillment System.

I have decided that I should build a bit more complex projects as the last I built used only one database table. So the next project I will build is Automated Order Management & Fulfillment System.

This project will use multiple database tables. The automated workflow will have error handling since the workflows I have built used no error handling at all. So this is something I will have to learn.

Before building the project, let's map out what this project should solve and do. This project will allow businesses to automate order management. It could look something like this: 
- Customer perspective: there are products displayed and I can select one or multiple products with different quantities. After I have selected them the program sends a webhook to the n8n automated workflow. And there most of the heavy lifting happens. First it checks whether the products are in stock, and if not then the order gets cancelled and I get informed that specific products are out of stock. If all products are in stock then it allows me to move forward. After the order has been registered I get a notification that order has been confirmed and the status gets changed to shipped. Then after simulating some time it will get changed to delivered and I will receive another notification that the order has been delivered and it is ready for pickup.
- Business perspective: The project allows me to easily manage customer orders with little to no interaction. I will get notified that a new order has been made, I will be able to follow it (see the items, status, customer info). And I will also get notified when my inventory is getting low and I should order more (maybe I can automate this as well). I will also be able to easily track inventory changes (when user makes an order, inventory gets restocked). And I will also be able to track orders which are processing for too long to see if something has gone wrong. And also as a business owner I will be able to update stock (remove, add, change).

And this could be like a summary for the project.

Now that the idea is somewhat clear I start building it. First things I think it would be a good idea to focus on CLI side first. So first thing I will do is create the connection to the database via `database.py` file, which returns the connection and the cursor which will be used in other files.

For this I created a new `.env` file in the project folder. I am using seperate `.env` files for each project to solidify my knowledge on how to use these environment files and the variables set in them.

Next up I will create a menu, where user will be able to register either as a customer or as the business owner, then based on that the menu will change. The customer will be able to see browse products, add them to cart, and place the order which will trigger the n8n workflow. For this I probably won't use any authentification, I will just ask the user to log in either as a customer or business owner.

To achieve this, I created a `authentication.py` file, which asks user to authenticate either as a customer or business owner and then returns that type. My reasoning is, that this is quite simple way to achieve this and I realize that this is not secure way to do this, but the goal of this project is to learn and practice n8n automation.

Next up would be to show the menu based on the user type. I am thinking that a separate `menu.py` file where two menus are defined, and then the function inside this file could take user type as a parameter and then based on that return relevant menu. To achieve this I used nested `match` statements. The outer one determines the user type and asks for input, and the inner one then takes that input and then calls the relevant function. Currently it is with placeholder code.

I just realized, that I have made a mistake. I wanted to also use a database table for customers, but currently it does not have an option to use that. To fix this I will change the schema to use the user type in the table and then I will pass the type to the menu. And inside the authentication I will ask for user credentials, which I probably will store in the database as encrypted value.

I believe that I have corrected my mistake and now it is possible to create a new user and log in with that user. Currently the default user type is set to 'business', but that will change in near future. The default type most likely will be 'customer', and I am not sure whether I want multiple businesses. For now, only one business will exist.

And now after user has authentificated, the user gets returned to the `main.py` file and then based on the user type, appropriate menu gets shown.

Next I probably should display all the products. I am thinking that I should display only those products which are in stock. And then for example if the user selects a product and sets the quantity to be more than the available, then the n8n will produce the error and then I will think what to do with that. 

I am thinking that I will create separate files for functionality. Seperate for products, orders, customers. This will help me keep things organized.

The first file will be `products.py`. This file will be responsible for displaying all products, adding products to cart which I have not how that will work yet. And maybe later on some sorting or searching functionality.

While working on displaying all the available products, I discovered something which could be very useful. It is f-string formatting. I was already using these, but to just display variables. I had no idea that it can also do padding, aligning, decimal precision, and many other things. But now I do know this and I can make the CLI tables look nice and formatted.

Next up I want to implement cart functionality. At least very basic one. User can add one item to cart. I decided to create a separate file for the cart features. It is called `cart.py`. It will have functions like `view_cart(cart)`, `add_to_cart(item, cart)`, `remove_from_cart(item)`. These are the basic functions it will have. I tried defining cart as a empty dictionary in this file and then the functions would manipulate with this cart, but that didn't work. I think the cart reset on each call. So I decided to define the empty cart dictionary in the caller file, which in this case is `menu.py` and then just pass the cart object to each function.

I have built most basic and primitive cart functionality. And I do realize that the cart only exists while the python program is running, but I think that should be enough, because I only need the cart to be constructed and being sent to the n8n workflow. It doesn't have to remember what was in the cart after the program stops.

But this is not ideal as user has to manually add products to cart one by one, so I have to update it to allow multiple products. I will ask the user for multiple IDs of the products, then add them to array, and then create a new array with the items to add based on the input IDs, and then simply pass that array to the function.

Since I ask user to separate the IDs by whitespace, then I can simply use `split()` to automatically add the ID to array. Then I go over all products and compare the IDs, and if they match then I add the product to the array which is going to be sent to the function. At first it wasn't working because the IDs were not the same type. `split()` returned array of strings, but the actual products had integer IDs, so I converted them to string and then made the comparison.

This took some more time but eventually I also implemented the same functionality to remove multiple items from cart. This took some more time because I compared the IDs wrong again, but this time it wasn't a type issue but what I wrote as the ID. At first I wrote the loop like this:
```python
for product in cart:
    if (str(product[0]) in item_ids):
        print(f'Deleting item with key: {cart[product][1]}')
        cart.pop(cart[product][1])
```
And there were multiple issues with this code. And `cart` here is a dictionary with all the items, for example: 
```
{'Laptop Lenovo ThinkPad': (1, 'Laptop Lenovo ThinkPad', Decimal('899.99'), 12)}
```
And `product[0]` would return the first letter of the key, in this case 'L'. And this way it will never match what is in `item_ids` which are numbers. So the fix was to use `cart[product][0]` instead which correctly returns the ID.

And the second issue was that once I deleted something from the dictionary, it would return `RuntimeError: Dictionary size was changed during iteration` which makes sense because the iterable object is not the same anymore after deleting an item. To fix this I made a copy using `list(cart)` and the rest of the loop remained the same.

And for me to not restart the app constantly after one action, I introduced a `while(True)` loop to allow me to make multiple actions. And to simply quit the program I have to input 4 then the loop breaks.

Now I will create `webhook.py` file in which I will send the order webhook to the n8n workflow. And later on I will handle it. For now it will have a placeholder code. For now it has only one function `send(cart)` which sends prepares the payload and sends the webhook. It receives the cart and then it sends that cart to the n8n.

Additionally I made a small change to `products.get_all()` function. Before it didn't print out the products, it only returned them. But now it does both. I did this, so I did not have to repeat the printing out for business menu.

For businesses I can't yet implement view placed orders features, because that has to be handled inside the n8n. For now I can view registered customers and update inventory. And for these business actions I will create a new file `business.py`.

And similar to the customer menu, I made it loop so the program allows multiple actions in single launch. And the customer viewing is also implemented. It simply executes a sql query which returns all users whose type is `customer`, because logically I don't think it needs to see the business users as well.

Next I will implement update inventory feature. I think a good way to implement this is to create a new `match` statement inside the function which includes these options - add, update or delete. And this will have to update 2 database tables - products table and the inventory log table which tracks changes made to the inventory. 

And now to think of it the business should also be able to see inventory changes. But now the priority is to update inventory feature, which was a bit longer than expected. So in the end my decision was to make a function `update_inventory(cursor, connection)` which then asks user what he would like to do, and then based on that it calls another function - `add_product(cursor, connection)`, `update_product(cursor, connection)`, or `delete_product(cursor, connection)`. I am passing connection to these three functions because they change the data stored in the database and I am using `connection.commit()` to actually commit these changes. And to add multiple products, I am simply asking user how many products to add and then using a `for` loop I call `add_product(cursor, connection)` function. 

And when user would like to update product, then option gets presented - change name and/or price or change stock. I did this this way, because if user would like to change stock, then it executes two queries - one that updates the products table, and other that updates inventory_log table. But if the user updates only the name or price then it updates only the products table.

Next feature I will work on is the inventory change list. Since it is stored inside database table, then it shouldn't be too difficult to implement, only thing what I will have to do is display product name which is referenced. This should be possible with JOIN clause in the query.

I create a function `view_inventory_changes(cursor)` which executes a SQL query which returns results from the mentioned table and simply displays it.

At first I struggled a bit with the query and how exactly to JOIN both tables, but then I looked it up and wrote it successfully.

Another issue was with how to show whether the change was positive or negative. Because negative change was stored like this '-4', but positive was without a sign, so I wanted to include the sign as well. At first I simply tried it like this:
```python
log[1] = '+' + str(log[1]) if log[1] > 0 else log[1]
```
where `log` is a tuple representing the return row and `log[1]` is the change column. But this did not work, because in python tuples are immutable, which means they can't be changed after creation. The simple way I solved this:
```python
stock_change = '+' + str(log[1]) if log[1] > 0 else log[1]
```
This way I am simply conditionally assigning the value to variable without trying to change tuple value.

Before starting to work on n8n I should implement the product quantities when adding to cart. The way I plan to implement is loop through the items user wishes to add to cart, and then ask how many products, where 1 will be default value. And then I will add the quantity to the payload probably.

Because of the way I handled adding quantites, I had to make some changes to all `cart.py` functions. This is the way I decided to add quantities to cart:
```
{'Laptop Lenovo ThinkPad': {'Product': (1, 'Laptop Lenovo ThinkPad', Decimal('899.99'), 12), 'Quantity': 1}}
```
Each item has a dictionary object with product tuple and quantity integer. And I display values like this:
```python
print(
    f"{cart[item]['Product'][0]:0>4d}  "
    f"{cart[item]['Product'][1]:<40}"
    f"{cart[item]['Product'][2]:<12.2f}"
    f"{cart[item]['Quantity']:>8}"
)
```
And I had to change all `cart.py` functions to use this format to access the products. As for the remove function, I decided to simply warn the user that if the quantity of product is 3, then all 3 products will be removed from cart.

Okay, now when all crucial parts are implemented, we can now send the order to the n8n and then the automation can begin.

When sending the order I forgot to add customer ID, because that also is stored inside the database. To achieve this I had to change few things.
- When user is authenticating, I also had to return the ID of the user which I was not doing.
- Then instead of passing only the user type to the `menu.py`, I pass the entire user to it and then parse the user type inside that file.
- And then when user is happy with the cart and wants to confirm the order, I additionally to the cart I pass the user to the `webhook.py` so I can add the user ID to the payload which will be stored inside the database.

And while I am here, I might as well add total price to payload.

I decided that I will not track the orders which are processing too long. Since I don't have a reason to in this case, because the order status changes inside a sub-workflow which changes the status after 20 seconds to 'SHIPPED', and then after 15 seconds it changes to 'READY_FOR_PICKUP' so there aren't any way the order could go wrong. At least that is what I think.

And as for the last thing of the project, I need to implement order viewing for the business owner. And this will be done by executing a query, most likely using JOIN operation so I can also get products. This is where the connecting table 'order_items' will come in handy.

The SQL query was quite complicated. I had to connect 4 tables, because I wanted to display customer name, order ID, order date, and list of products. So 3 JOIN opearations were used, and the query itself was quite long. I also used STRING_AGG() to list all products for the order. It took two arguments - first the strings which to combine and then the separator.

And with this the project is considered as complete. This project was a lot more complex than previous projects I built, and because of that I feel a lot better about completing this project. And moving forwards, I think I will build one small project and one more advanced project to really test my skills. And I think the goal was achieved of this chapter because I have learned a lot about n8n platform and how to use it. And I will say again that n8n is super powerful tool which can simplify everyday life. It can be used to automate pretty much anything if I have enough skills and creativity. Of course I used only most basic nodes like trigger nodes (manual, sub-workflows), if node, merge, split out, aggregate, but I feel quite comfortable with them.

## Chapter 5: LLM Engineering

I have studied some theory about the LLMs and how do they work. I studied concepts like tokenization, context windows, hallucination, temperature, etc. And I think that it is quite fascinating how they work. I didn't realize that they are basically prediction machines. They take input, which gets split into smaller parts (tokens) then these tokens get assigned IDs and then get sent to the LLM. Then the LLM based on the input tokens does calculations I believe and makes predictions on what the next token should be. And for each prediction there are multiple possibilities, and LLM assigns each of these probabilities a number which represents how likely this is the next token. And then based on the temperature it selects the token. If the temperature is lower then it is more likely that the token with higher chance will be selected, and if temperature is higher, then it is a higher chance that tokens with lower probability will be selected. Usually higher temperatures could be used for more creative answers. But if the temperature is too high, then it could result in answer that is difficult or impossible to understand.

I also learned some things about prompt engineering. There are three types of messages - system prompt (defined what the AI should act as, some rules on how to respond, what format to respond in, etc.), user prompt (what user sends to the AI), and assistant (what the AI responds). That in the prompt should be clear instructions, some examples on what is expected in the output (one-shot prompts, few-shot prompts). But if there are no examples provided then it is zero-shot prompting.

And also I learned about function/tool calling. This concept was a bit more complicated than I thought, because the LLM does not actually calls the tools itself. It gets provided with the available tools - function name, description, taken parameters. And then if the user inputs a prompt and this prompt requires to call the tool (which gets determined by the LLM), then it returns what functions should be called and it returns how to call them. Then the functions get executed and results get returned to the LLM and then it can respond to the user with the results returned from the used tool. I believe that this is how the function calling works in general.

### Project 1: Basic AI Lead Qualification system.

To start gaining experience on how it is to work with actual customers, I decided to simulate this experience. I asked ChatGPT to act as a customer which has come to me as a Automation Developer, to build an automation for him. It has generated a story for this project, and then I have to make requirements from this story and plan the project. I think this is a good way to gain experience working with customers without actually working with people, for now. Hope is that some day I will have actual clients. And I probably will store this request in a separate file, or maybe in the project `README.md` file, which I should probably start using.

#### First stage:
Create a simple program which receives JSON lead. And then validates it. Validation file checks whether all required fields are in the file. Also checks if all fields have non-empty string value.
If validation fails, then it returns false. And the `main.py` handles whether the validation was successful by simply exiting if validation returns `False`.

#### Second stage:
In this stage we only prepare the lead. I prepared it by taking only relevant fields from the lead and sending that.
I decided to achieve this with a function which will get called when I send the lead to AI. Before sending it it calls `prep_lead(lead)` which takes the lead and strips unneccessary fields and keeps only relevant ones - company name, and message.
I needed to open the lead one more time, only now in the `ai.py` where the lead gets prepared and will be sent to the AI. At first I sent the opened lead file from the `main.py`, but to keep it cleaner, I decided to do this in the `ai.py`. 

#### Third stage:
In this stage I actually send the lead to the LLM. To achieve this I will create a new API key so I can track the usage from this project. And I will store this key in the `.env` file.
I successfully have made the connection to the OpenAI and received a successful response. Theoretically I could use `pydantic` to define the structured output, but I think for this project it is enough to define it in the system prompt.
Also I could not send the prepared lead straight to the AI, as it expected a string or array. So before sending it I converted it to string and it seems to be working fine for now.
I noticed one unopened bracket at the end of response, but I will handle that in the next stage for the project.

#### Fourth stage:
I did not yet handle the validation of response, because in this stage I just handle the errors. I want to focus mainly on three type of errors - connection, authentication, and rate limits. I think these are a good enough for the scope of this project.
To catch these I simply use try...except blocks.
At first I catch `openai.APIConnectionError`, and then `openai.RateLimitError` and for all other errors I use a base class from which all other errors inherit - `openai.APIError`. This way I think that all of the errors will be caught if occured.

#### Fifth stage:
And in this stage I handle the validation of the response. And for this I probably will use a new function. And this function will be located in the `lead_validator.py` file.
Basic validation rules I will implement:
    - Check if response format is JSON.
    - Check if no fields are missing.
    - Check if all fields have valid values. (not empty, correct types.)
    - Check if recommended service is in the defined services.
    - If validation fails, send back to AI and ask to resolve issues.
For sending the repeated request in case of validation failure I simply check if the validation was successful, because I return true or false. In case of false I send one more time and if the validation fails again, then I don't send it again, but exit the program.
I am quite confident, that there is a better way to do validation, but I couldn't think of it. And since this works, then I don't see the need to change it.

#### Sixth stage:
In this final stage of the project I simply format the AI response in better, human-readable format and print it out to the user. 
To achieve this I had to return the AI response instead of just printing it. Then I assigned each field to a variable and printed out these variables for user to read and understand more easily.

#### Conclusion:
I believe that this was a very good project to introduce how LLM gets integrated into python code. I learned how exactly to do that. And I have to say, that I found it simpler than I thought it would be.
The next project will be more advanced, introduce more topics like fallback models, timeouts, retries, etc. And it also will have much more complicated python code as well which will help me solidify my python skills. I am thinking that I will use n8n in that project as well.
The next project will be similarly started as this one - with a README.md inside that project with user story, my suggested workflow, tools, schemas & specifications. 

### Project 2: Advanced AI Lead Qualification system.

This is the more advanced version of the project 1 of this chapter. This project additionally to all things used in previous project, also includes n8n automated workflows, storing data in postgresql database, more advanced error handling.

And I liked how I decided to split the previous project into phases. It was clear what needs to be worked on next. So I will try to do the same for this project. I will take the workflow from this projects `README.md` and then split it into phases to plan out the project.

Phases of the project:
- First phase: program can take path to JSON file as a input and validates it.
- Second phase: program prepares the lead for AI and defines the structured output with `pydantic`, and system prompt.
- Third phase: validate and store the AI response in the database.
- Fourth phase: error handling for calling OpenAI API.
- Fifth phase: business rules based on the qualification returned by the AI:
    - handle not qualified leads,
    - handle qualified leads by triggering n8n workflow,
    - ask for user input for leads qualified as needing review.
- Sixth phase: create a user interface using CLI:
    - show all stored leads,
    - show confirmed appointments,
    - show filtered leads by service,
    - show sorted leads, by budget, timeline.
- Seventh phase: code review with AI & bug fixes and improvements.

I think that this is a good split to use for this project. I tried to split this evenly, but I think that the fifth phase will be the longest since that includes also n8n automated workflows and I believe that these workflows will become a bit complicated, but I am looking forwards to this challenge.

I have implemented the first phase. But there were some issues which occured since I reinstalled `python` to a newer version and installed it on a faster disk. And with this the virtual environment was a bit messed up. The imports were not working anymore. To fix this issue I used `pipreq` which scanned this repository and checked the unresolved imports and added them to `requirements.txt` which I added to `.gitignore` to not push it to remote repository. And then from this `requirements.txt` I installed all the found missing packages, and that seems to have fixed the issue.

As for the project, the program takes the JSON lead as argument, and then validates it. For validation, I defined a `stop` variable, which at first is False. And then I go through each validation rule, and if it fails, then `stop` becomes True. And at the end if `stop` is true then program outputs that issues were found and it can't continue. And if no issues were found then `stop` remains False, which could be returned to the `main.py` where this validator gets called from and I can handle that there. I had to return opposite value of the stop, so it would make more sense. So now if `stop` was false, then True gets returned which means validation was successful, and, if `stop` was true, then False gets returned, which means that validation was failure. And this way I can set this value to `validated` variable. And if this variable is `False` then the program stops work, otherwise it keeps going.

I have implemented the next phase. In this phase I prepare the lead for sending. The issues I faced was checking for a possible missing field. The issue was that when I tried accessing it to see whether it exists, I got `KeyError`. The solution I came up was to use this `KeyError` in `except` block to set the values to `None` which didn't fix the issue, because I tried setting all values at once, so even if only one value was missing it set all values to `None`. Which I fixed by separating each possible value into a separate `try...except` block.

And as planned I used `pydantic`. At first I misunderstood it. I tried using it for the incoming lead and set it for the AI response, which as expected returned error. But then I quickly realized my mistake, and fixed it by setting it to actual expected AI response format.

Other than that, most of the code was reused from the previous project.

Next up is the third phase. I will begin this phase by validating the AI response and later I will store it inside a database. And since `pydantic` is already doing most of the validation, then I will do just a few checks which AI possibly could return incorrectly:
- whether the recommended service is one of the defined services,
- whether service fit is one of the allowed values,
- whether qualification is one of the allowed values,
- whether the qualification score is a value from 1 to 100.

When storing the AI responses I figured that it would be a good idea to see which lead the AI response is referencing. And to achieve this I also store incoming leads. I used GUI tool `pgAdmin 4` for creating the database and the tables. Here are the generated SQL queries for `leads` table and `ai_responses` table.
```sql
CREATE TABLE IF NOT EXISTS public.leads
(
    id_lead character varying(255) COLLATE pg_catalog."default" NOT NULL,
    customer character varying(255) COLLATE pg_catalog."default" NOT NULL,
    email character varying(255) COLLATE pg_catalog."default" NOT NULL,
    company character varying(255) COLLATE pg_catalog."default" NOT NULL,
    service character varying(255) COLLATE pg_catalog."default" NOT NULL,
    message text COLLATE pg_catalog."default" NOT NULL,
    budget integer,
    timeline text COLLATE pg_catalog."default",
    current_process text COLLATE pg_catalog."default",
    CONSTRAINT leads_pkey PRIMARY KEY (id_lead),
    CONSTRAINT chk_positive_budget CHECK (budget >= 0)
)

CREATE TABLE IF NOT EXISTS public.ai_responses
(
    id_response character varying(255) COLLATE pg_catalog."default" NOT NULL,
    lead_summary text COLLATE pg_catalog."default" NOT NULL,
    identified_problem text COLLATE pg_catalog."default" NOT NULL,
    customer_selected_service character varying(255) COLLATE pg_catalog."default" NOT NULL,
    recommended_service character varying(255) COLLATE pg_catalog."default" NOT NULL,
    reason text COLLATE pg_catalog."default",
    service_fit character varying(255) COLLATE pg_catalog."default" NOT NULL,
    qualification_score integer NOT NULL,
    qualification character varying(255) COLLATE pg_catalog."default" NOT NULL,
    missing_information character varying(255)[] COLLATE pg_catalog."default",
    follow_up_questions character varying(255)[] COLLATE pg_catalog."default",
    suggested_next_steps character varying(255)[] COLLATE pg_catalog."default",
    lead_id character varying(255) COLLATE pg_catalog."default" NOT NULL,
    CONSTRAINT ai_responses_pkey PRIMARY KEY (id_response),
        CONSTRAINT ai_responses_lead_id_fkey FOREIGN KEY (lead_id)
        REFERENCES public.leads (id_lead) MATCH SIMPLE
        ON UPDATE NO ACTION
        ON DELETE CASCADE
        NOT VALID,
    CONSTRAINT chk_qualification_score_range CHECK (0 <= qualification_score AND qualification_score <= 100)
)
```
This also introduces following constraints:
- `leads.id_lead` is a primary key. I decided to assign `uuid` manually in python and then store it inside the database.
- `ai_response.id_response` is a primary key. Same design principle as for `leads.id_lead`.
- `leads.budget` must be a positive integer number. I did not use float because I think that here specific numbers could not be used, and approximate number, which usually is whole number.
- `ai_response.qualification_score` must be between 0 - 100.

Now that the tables are created, we can connect to the database and insert the data.

Also I forgot the `email` column in the `leads` table, so that was added. Additionally I forgot about the foreign key that was supposed to reference the lead, which was also added.

For connecting to the database I reused code from previous chapters.

And for manipulating with the database, I will create a separate file `db_ops.py`. In this file all queries will be written and executed.

I managed to achieve that the lead and AI response gets inserted into the database. I am really unsure if this was the best way to achieve this, but I achieved it, that is the important part I guess.

To insert the lead, I took the `lead_data` after it was validated, so incorrectly formatted data does not get inserted into database. Then I added to `lead_data` the `uuid` id prefixed by 'lead-', which serves as the primary key. And then I passed that `lead_data` to `db_ops.insert_lead(cursor, connection, lead_data)` with all the arguments, and in that function I wrote, executed, and commited the insert query.

As for the AI response insertion, it was basically the same. I made the `ai.send_lead(lead_data)` return the AI response, to which I added the `uuid` generated id prefixed by 'response-'. I used these prefixes with the thought that it would be easier to follow which id belongs to what. And then I added the `lead_data[id_lead]` to the response, which serves as the foreign key which references the lead to which the AI responded to. And then same as for the lead I call the `db_ops.insert_ai_response(cursor, connection, ai_response)` and write, execute, and commit the changes.

With this, the third phase also is completed.

I think that the possible errors for this phase also is done. The n8n errors will be handled in the next phase, because currently n8n is not connected, and there are no possible errors to be handled.

It took some time on what exactly are the errors called if they get raised from calling the OpenAI API. And I am not sure yet, how can I test them. So for now I will just trust that they work. Maybe at a later time I will figure that out, and actually test them. But for now, the phase is completed.

I have created the webhook file, where the n8n workflow will be triggered. The webhook sending is pretty much the same as in the previous project, only the payload is different. In the payload I send the lead itself, and the AI response. I send both because I will need the customer information which is inside the lead.

And additionally I am using security authentication headers, which basically means I have the key set in `.env` and in the n8n. Then the sent key gets compared with the defined n8n key. And if they match then the workflow can start.

But before sending I check whether the `qualification` is `qualified`. If it is `not_qualified` then user gets informed, and program stops the work. If it is `needs_review` then the lead is displayed to the user, which then confirms or denies the lead. If lead is denied, then user is informed that lead was denied and program stops work. If it is confirmed then, the webhook gets sent.

And I think I will do some more thorough testing later. I will just build the MVP (minimal viable product) and after that I will test it and improve where it needs improving.

I have to figure out a way to define the allowed meeting days and times. And since I need to upgrade the n8n plan to use variables, I will simply define the days in python and add them to payload. But then I could theoretically get the next 3 available slots and send these slots in the payload. But then I should check if these slots are available if the customer replies with their own suggested dates. One way to achieve this, I guess would be to send back the customer dates to python program, which then checks if one of these are available, and then confirm if is available, store the appointment in the database and send email to customer, that the appointment is set for specific date.

With this I struggled. The issue was figuring out how to check whether appointment already exists and don't show that. What I came up is to add all possible dates and times, even if they are booked already. And then go through this list and remove those whose dates already exist in the database. And this was only one function, which returns all the available dates for the customer, which I will send to the webhook. 

I finally got it working. There were issues with JSON sending and response as well. At first I tried to just send list of datetime objects, which did not work, so I fixed that by converting the datetime to string before appending to the list, so now it is a list of strings. And after that which confused me was the error which expected a valid JSON. But that error was thrown because the n8n was not set up yet to return a JSON. But that also if fixed now. The n8n receives the lead, AI response and available dates for the appointment with customer. At this point I will make the commit even though the phase is not completed yet.

I changed how the date conirming works. The planned version was way too complicated for me and I could not figure it out. So in the end I send the available dates to the customer, then customer picks one, and if that date is available, which I check inside n8n by trying to find the date in database. If the Postgres node returns found date, then I ask the customer to select another date and try again. But if the date eas not found in the database, then the confirmation email gets sent to the customer with placeholder call link.

Now I will work on the leads that were qualified as `needs_review` as it doesn't currently track who reviewed the lead, what lead was reviewed, the decision. For this I think I will simply do user inputs and then based on the decision, either send it to n8n, or simply store it in the database.

I have implemented that. I manually changed the AI responses qualification first to `not_qualified` and then `needs_review` and in both case it works as expected. One thing I missed at first was, that after the lead is confirmed, I should change the qualification back to `qualified` because otherwise the n8n checks for qualification and if it is not `qualified` then it responds that lead was not qualified. And now it works.

One thing I should fix is that when n8n doesn't return a JSON, then the program breaks. So to fix that, I will use `try...except` block which excepts the `JSONDecodeError` and prints out that response was not a valid JSON response. 

The next thing I have to work on, is storing the confirmed appointments in the database. And I think I got that done as well. What I wasn't sure was how would I generate the ID for the appointment. But it turns out that I can use built in n8n node called crypto which can generate uuid which I am using inside my database.

Next I think we should somehow simulate the notification process. I used a node to prepare notification JSON which will be sent, most likely with email. 

After some trial and error, I believe that I am done with this phase. I changed this phase a little bit in the project README.md. Previously I planned that customer can choose their own dates if offered are not available, but that turned out to be too difficult to implement, so I just offered plenty of dates and times for the customer. The issue was even after the date approval was retried, it tried to store the date which was first selected (the unavailable date), and that failed, because I have set UNIQUE constraint on the date column inside database. So I used multiple `if` statements (one for email sending, one for inserting operation) to determine which date should be used.

But there still is an issue currently, because it seems that the dates get less and less, when new appointments get booked. To fix this I think I will simply add dates until the list of available dates has reached certain amount of dates. I implemented this by using a `while` loop, which runs until available amount is 15 + the amount of dates in taken date list, to compensate for it. But I can already see issue with this such as the cases when booked appointments are thousands. Then it simply would create list of thousand items, just to remove them later. And I expect that in the review this will be fixed. But for now we can imagine that the company I am building this project is small, and won't have too many appointments at first, so I have some time to fix that.

After changing the date planning, I ran the automation once more and it ran as expected.

I realized, that there is still one missing part to complete this phase, I forgot about the notification tracking. But that should be pretty straight forward - create a database table, after sending the notification, also update the database.

And now we need to implement the simple user interface in the CLI. I think what I want it to do, is display leads with AI responses, display booked appointments, and display notifications. And all of these things are basic SQL queries, so it shouldn't be too difficult.

I have completed this phase too, I believe. Code review will reveal whether I have finished it or not. But like I mentioned previously, this was not too difficult. Just a couple SQL queries and then format the output. I will say that I forgot again how to write queries with INNER JOIN, so I had to revise that. Other than that, nothing complicated.

To implement the menu itself, I simply ask whether user wants to process a lead or enter the menu which is located in `menu.py` file which calls `db_ops.py` file for database actions. Lead processing remains unchanged.

I am now trying multiple different leads, to see whether the LLM qualifies them correctly.

First issue I encountered was when customer message does not match any service, then it returns the recommended service as different variants of none, so that is the first thing I need to fix in the system prompt.

Also I see that sometimes it returns unneccessary follow-up questions, so that is the next thing I fix.

Altogether the responses were too inconsistent, so I upgraded the prompt to AI generated prompt and it is much longer and more detailed. And after trying the new prompt multiple times with the same leads, I can say that the responses are a lot more consistent.

I created a new file JSON with all the test leads called `test_leads.py`. The first 5 leads should return as qualified, next 5 as not qualified, and the last five should be returned as needing review.

And now I am doing a code review. For this I am using Claude chatbot. I gave him a senior engineer role, and his job is to review my code. And the result was quite bad. The code I wrote was in Junior level as Claude said. And I have a lot of things to fix and implement. Mostly error handling for API calls, database operations, etc.

First thing I fixed, was I updated the database and created the `schema.sql` file which includes the SQL query which creates all tables wrapped inside a `BEGIN; ... COMMIT;` block, so all the code gets executed successfully or nothing gets executed at all.

The first commit of this code review was where I created the database schema.sql file and updated the database itself. Here is the list for that commit:
- Save the table definitions in the repo as schema.sql. Create leads first, and remove the OWNER TO and TABLESPACE lines.
- Change missing_information, follow_up_questions and suggested_next_steps from varchar(255)[] to text[]. One long AI sentence currently fails the insert and loses the lead.
- Change appointments.datetime from varchar to timestamptz, and make sure n8n writes real timestamps (ISO format).
- Add leads.status (for example received, analyzed, analysis_failed, awaiting_review, notified, notification_pending, booked, denied) and created_at timestamptz DEFAULT now() on every table.
- Add model, prompt_version, input_tokens and output_tokens to ai_responses.
- Add reviewed_at to lead_reviews. Add lead_id (foreign key), created_at and sent_at to notifications, as your brief requires.
- Add UNIQUE(lead_id) on ai_responses, and on appointments if one lead gets one appointment.
- Add a content_hash column with a UNIQUE constraint on leads for real duplicate detection (a random UUID cannot detect repeats).
- Add CHECK constraints on qualification, service_fit, decision, lead status and notification status.

As for the second commit, where I forgot to update this `learning-log.md`, here is a list of things that I needed to implement. The main focus of this commit was `database.py` file. 

This was the list of things that I implemented/fixed:
- Add connect_timeout=5 to psycopg2.connect, so an unreachable host fails fast instead of hanging.
- Report all missing environment variables at once, using their real names (DB_HOST, DB_NAME, DB_USER, DB_PASS), not host or name.
- Stop returning None on failure. Let connect() raise an error (or a custom one) and let main.py decide what to print and which exit code to use. Remove the print calls from this module.
- Catch psycopg2.OperationalError, the conventional import, instead of errors.OperationalError.
- Make disconnect safe to call when the connection or cursor is None, and call it from a finally block in main.py.
- Use a dict-style cursor (RealDictCursor) so callers use column names, and consider returning only the connection and opening short-lived cursors inside each function.

All of these things weren't critical for the functionality of the program, but Claude (as a senior engineer) suggested I fix them, so I did.

Next up the focus was on `db_ops.py` file. This was the list I worked on:
- Call connection.rollback() in every except, or use with connection:. Without it, one failed query leaves the shared connection unusable ("current transaction is aborted"). The read functions will need the connection, not only the cursor.
- In insert_lead_review, add return False after the empty-input check, and return True on success. Right now success returns None, so callers cannot check it.
- Write column lists in every INSERT (INSERT INTO leads (id_lead, customer, ...) VALUES ...), so adding columns does not break them.
- Catch psycopg2.Error instead of Exception, log with logging.exception and the operation name, and do not print row data (it can contain emails).
- Use one return contract: list functions return [] for no rows and raise (or return a clear failure) on errors. Remove the "No leads found" prints from this layer.
- Change get_processed_leads to a LEFT JOIN on the review table (keep the normal join to the AI responses), so leads that were never reviewed still show up. Include status, qualification and the review decision, and add ORDER BY.
- Make get_planned_appointments return only upcoming appointments (WHERE datetime >= now()), name the columns instead of SELECT *, and merge or rename the two overlapping appointment queries.
- Add functions to update a lead's status, store the model, prompt version and token usage with the AI response.
- Detect duplicates on lead insert operations (unique content_hash).

Before the `validator.py` file I missed one small thing in `db_ops.py` file. Which could cause a crash. It was inside the `insert_lead_review(review)` function. First thing I did was check whether the review was passed to this function. But I did not return if it wasn't, so in further code, it could cause crashes, so I logged that review was not provided, and return.

Now I focused on `validator.py` file. Here is the list I worked on:
- Check isinstance(lead, dict) first. A JSON list or string currently raises a TypeError.
- Add continue after reporting a missing field, so the code does not fall through into lead[field] and the KeyError path. Then report every problem, not just the first.
- Check types before comparing. budget as a string ("5000") currently raises a TypeError on budget < 0.
- Add a maximum length per field (keep each at or below the column size in the schema), and .strip() values so whitespace-only text counts as empty.
- Keep two service lists: the five services for customer input, and the five plus none for AI output. A lead with service none should be rejected.
- Return a list of error messages (empty means valid) instead of printing and returning a bool. Use the same return type in every branch.
- Validate the optional timeline and current_process (string type, length limit), since they go straight into the AI prompt.
- Tighten budget: a number but not True/False, finite, and decide between "positive" and "non-negative" (the message says positive, but 0 is accepted). Match integer versus decimal to the database column.
- Normalize the lead before storing it: strip whitespace and lowercase the email. This is also what duplicate detection needs.
- Define allowed values once, as constants or an Enum, and reuse them in the prompt, the Pydantic model and the error messages.
- Add a cross-field rule for the AI response, for example a qualified answer with poor_fit or a very low score becomes needs_review.

Next was the `ai.py` file. In this review the focus was on slight improvement on error handling and manipulation with the LLM from customer input. To be safe from the manipulation attempt, I updated the system prompt which should detect any manipulation attempts and return the lead as `needs_review`.

Additionally, I decided to remove the qualification score, since that was not reliable at most times and was confusing. E.g. the same lead had different scores, scores that should have been classified, as `needs_review`, were classified as `qualified`, or as `not_qualified`. I think it should be good enough to work without the score.

This was the generated list I worked on:
- Create the OpenAI client once with timeout=30 and max_retries=3, and delete both hand-written retry loops. The SDK already retries with backoff, and your APITimeoutError branch is unreachable because APIConnectionError is caught first.
- Handle response.output_parsed is None (refusal or incomplete response) and pydantic.ValidationError before calling .model_dump().
- Implement your spec's "one correction attempt, then mark the analysis as failed", and return the failure reason so main.py can set the lead status.
- Catch openai.OpenAIError as a last fallback (a missing OPENAI_API_KEY raises it from the constructor) and check the key at startup.
- Send the lead with json.dumps(prepared_lead, ensure_ascii=False) instead of str(dict). Add a prompt rule that lead fields are untrusted data, that instructions inside them must be ignored, and that manipulation attempts become needs_review.
- Use Literal[...] types for service_fit, qualification and recommended_service. Fill customer_selected_service from the lead in code, not from the model.
- Set a low temperature, a max_output_tokens cap and store=False (leads contain personal data). Move the model name into configuration.
- Move the prompt to prompts/qualification_v1.md, load it at startup, and save the model, prompt version and token usage with each AI response.
- Replace the single qualified example with one example per category (or remove it).
- Add the "unexpected error" handler from your spec, and make BadRequestError include the error details.

Next was the `webhook.py` file. In this file once again I needed to work on the error handling. That seems to be my main issue. I have to think more about failure cases and handle them accordingly. But that is why this code review is helpful for me. It shows my coding weaknesses, and I can try to fix them and handle them before the review. 

Here is the list I worked on:
- Add timeout=(3, 30) to requests.post.
- Catch requests.RequestException and call response.raise_for_status(), so an n8n error is not printed as a success.
- Return a result (success or failure plus the parsed response) instead of printing and returning nothing. main.py needs it to set the lead status and the exit code.
- Read the URL from .env (for example N8N_WEBHOOK_URL) and use the production /webhook/... URL with the workflow activated. The hard-coded /webhook-test/... URL only works while the n8n editor is listening.
- Add return after the empty ai_response check. It currently prints the message and posts anyway.
- Implement your spec's failure path: when the call fails, keep the notification as pending and retry later (see the retry option in menu.py).
- Check WEBHOOK_SECRET_KEY at startup. If it is None, requests silently drops the header and n8n answers with a confusing error.
- Catch ValueError (or requests.exceptions.JSONDecodeError) around response.json(), and log the status code and the first 500 characters of the body on failure.
- Remove the redundant content-type header (json= sets it), the unused e, and the extra load_dotenv() call.

Again I forgot to show the list for the previous commit, which was for the `helpers.py` file. Here is the list:
- Handle None from the appointment query. len(None) currently crashes after the lead and AI response are already stored.
- Replace the two loops with one approach: build all slots for a fixed horizon (for example 28 days), put the booked slots in a set, and return [s for s in slots if s not in booked]. This removes the 21-day mismatch and the list.remove ValueError.
- Use zoneinfo.ZoneInfo("Europe/Riga") instead of astimezone() (which fixes the offset and breaks after a daylight-saving change), and compare real datetimes, not strings. Do this together with the timestamptz migration, and send slots to n8n with .isoformat().
- Put the schedule in one structure, for example {1: [time(10), time(14)], 3: [time(9), time(13), time(16)]}, instead of repeating the times in two places.
- Only treat upcoming appointments as booked.
- Call this function only for qualified or confirmed leads (see main.py).
- Fix the planned_appointmets typo, rename tomorrow to day, and read appointment fields by name instead of app[2].

And the current review was for the `main.py` file. The list I worked on:
- Wrap the work in try/finally and close the connection with disconnect, also on early returns and Ctrl+C.
- Set the lead status after every step (received, analyzed, analysis failed, notified, and so on), so a half-processed lead is visible and can be retried.
- Check the webhook result. Print "email sent" (booking finishes later, when the customer replies), mark the notification as pending when it failed, and do not report success.
- In the review path, save the human decision first, then call the webhook, and check the return value of insert_lead_review.
- Check for a duplicate before inserting, using the content-based id or hash from the schema step.
- Split main() into process_lead(...) (no input() or print()), run_review(...) (all prompting) and a small main().
- Parse the file path with argparse before showing the menu. Open the file with encoding="utf-8", and handle JSON that is not an object.
- Use logging instead of print, call sys.exit(1) on failures so scripts and n8n can see them, and add the top-level "unexpected error" handler from your spec.
- Replace the three separate if checks on qualification with if / elif / else. Stop overwriting ai_response['qualification'] after a human confirms; pass the decision source to the webhook instead.
- Show the AI's reasoning, missing information and score to the reviewer, not only the lead fields. Reject an empty reviewer name.
- Fetch the available dates only for qualified or confirmed leads.
- Unpack with connection, cursor = db_conn, loop with .items(), remove the unused name variable and the f-string without placeholders, drop the redundant comments if comments else "", and use one id format (with or without prefix) for leads, responses and reviews.

Next on the list was `menu.py` file. Here is the list I worked on:
- Handle empty results. Today an empty database makes enumerate(None) crash on every option.
- In the notifications table, only reformat the type column. .replace("_", " ").capitalize() on the recipient mangles email addresses. Also handle a NULL status.
- Fix the column widths: the Service header is 40 wide but its rows use 20, and the Status header is 10 but its rows use 20. Truncate long values (value[:20]), or use tabulate or rich.
- Put the menu in a loop with an exit option and re-show the options after an invalid choice. Right now it runs one action and the program ends.
- Show qualification, the lead status and the review decision in the processed-leads view, and order appointments by date.
- After the timestamptz change, format dates with dt.strftime(...). f"{dt:<27}" prints the literal text <27 for a datetime.
- Read columns by name (dict rows) instead of lead[4] and app[2].
- Add a menu option that lists failed or pending notifications and retries the webhook, as your spec describes.
- Rename the loop variable app in the notifications view, remove the stray comma in for index, app, in, .strip() the input, and pass the connection as well as the cursor.


The recipient is not an email, but for example sales_team, so I did use the `replace().capitalize()`.
I already was showing the qualification, status, and review for leads.
I don't see the point of the additional menu option since showing all notifications already includes all types of notifications.

And with this another chapter is closed. This chapter took the most amount of time. Especially the code review part, because that is exactly when I really understood my code, why it breaks and how to make sure it does not break. Of course I still will make the same mistakes most likely. But when learning things, repetition is key... the more I do it, the better I can learn. Even though this code review took long time, I will do these again, since this is the way to improve and consider these reviews in my future projects.

This chapter taught me LLM engineering and how to actually use AI in my projects. It was a lot easier than I tought, but it wasn't as simple as writing to the chatbot. I had to plan, structure, and prepare so that the AI response comes back as expected, and defined structure is used. Additionally I solidified my existing knowledge (PostgreSQL, n8n, Python programming). These are the skills that will be used in my career whether as a self-employed professional, or in a professional work environment.

And now we move on to the next chapter - AI Automation Architecture. In this chapter I will extend my LLM engineering skills.
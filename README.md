# Technical Assignment

Thank you for being so interested in the Django Engineer role at _! 
We want to ask you to please submit a small assignment for us to evaluate and discuss.

Included here is a **Django** project. 
I've included instructions on what we'd like you to complete below. 
Feel free to interpret any ambiguities as they make sense to you. 
Not all tasks have only one correct solution - what's important is that you can justify your decisions and meet the specifications.

## Introduction

At _, **RMs** (Relationship Managers) are in charge of a set of clients' affairs. 
Occasionally, clients must submit some documents to their RM for various reasons.

RMs email the client, asking them to reply and attach the requested documents. 
However, when an RM has many clients, this process becomes quite messy and hard to track.

The included project provides (via **Django Admin**) a very basic interface for staff to:
* Manage users and relationship managers
* Manage clients and their documents (e.g. upload)

Your job is to help build out, fix, and improve this system so that RMs don't have to spend all their time manually uploading documents.

## Setup

The project includes a database that has been prepopulated with sample data so that you can get started.

1. After cloning this repository, check out a new branch for you to work on, e.g. `assignment` (**Note: DO NOT commit your changes to the `main` branch**)
2. Create a Python virtual environment with a recent Python version and install the `Django` package.
3. Activate the virtual environment.
4. Start the development server by running `python manage.py runserver`.
5. You can now access the system by navigating to `http://127.0.0.1:8000/admin/` in your browser.
6. To log in as the super admin user, use `admin` and `adminadmin` as username and password respectively.

Note: All the other users that have been loaded have their password set to `adminadmin`.

## Tasks

### Features

<details>
<summary><u>✅ Automate the collection of documents</u></summary>

> Provide a way for an RM to create a "document request" for a specific client.
> When the request has been created, the system will email the client to ask them for a document.
> The email should include a link via which they can then upload that document.
> The system can then notify the RM of this.
</details>

<details>
<summary><u>✅ Active Client Filter</u></summary>

> You'll notice that the Client Admin shows only active clients. 
> This can be confirmed by deactivating a client - you'll see that the client is no longer visible.
> While this is normally useful (to prevent irrelevant data from clogging up the UI), we may have cases where inactive clients return to be active again. 
> In that case, we want to re-enable them. However, we can't do that if we can't find them. 
> Add a filter to the Client Admin screen, which lets the user show inactive clients.
</details>

<details>
<summary><u>✅ Document Access</u></summary>

> Documents (i.e. the actual files) must be accessible to the RMs when needed.
> However defining a URL route to the document folder might introduce a security risk.
> While the URL for a document can only be obtained by a logged-in staff user, the URL itself is not protected, and if someone external got a hold of such a URL, they could download the file. 
> Can you develop a way to let RMs download documents while keeping a document's URL secure and using the appropriate authentication mechanism?
</details>

### UI Improvements

<details>
<summary><u>✅ Admin List</u></summary>

> The Client list has a few UX-related features that make the user's life easier. 
> What else can you add? And are these features relevant to any of the other Admin screens?
</details>

<details>
<summary><u>✅ Admin View/Edit</u></summary>

> When you add/edit an item on any Admin screens, the form layout is auto-generated but won't always be nice. 
> Can you improve the layout in any way? Django admin has some very useful customization options for that.
> 
> It would also be nice if the user had an overview of a client's documents when viewing that client.
</details>

<details>
<summary><u>✅ Selecting from Lists</u></summary>

> In the admin change views, you will be selecting an item from a drop-down in certain places, e.g. selecting an RM for a client.
> However, after a while, those lists may grow very long, and finding something in them could be tedious. 
> Can you think of an improvement that would improve this?
</details>

### Bugs

<details>
<summary><u>✅ Deleted Data</u></summary>

> Somebody deleted a client from our back-end recently, and suddenly a bunch of documents went missing. 
> Can you find a bug that would cause something like this? 
> How would you fix it and ensure that something like this doesn't happen again?
</details>

<details>
<summary><u>✅ Blank Fields</u></summary>

> Hopefully, you have noticed some records with blank field values in the Admin. 
> Can you think of a way to prevent staff from leaving those fields blank? 
> And what do we do about the records with blank values? 
> Can you come up with a way to fix those automatically?
</details>

<details>
<summary><u>🤨🤔 Too Many SQL Queries</u></summary>

> The Client Admin screen displays information that is not contained in the Client table when displaying the list of clients.
> That means we will execute extra SQL queries to retrieve that data - in fact, it creates an extra query for every client shown.
> Can you think of a way to minimize the number of queries without reducing the information shown?
</details>

### Bonus

<details>
<summary><u>✅ Unit Testing</u></summary>

> For bonus points, can you add any unit tests that would help bolster the robustness of our product? 
> Even one or two tests can show us that you are familiar with how unit testing works.
</details>

## Submitting your Assignment

1. Once you're done with all the tasks above, commit and push your changes to the branch you created.
2. Create a Pull Request on Github that merges your branch above into `main`.
3. Send an email to _ with a link to the Pull Request

We'll use that Pull Request to review the assignment with you.

## Notes

* We recommend setting 5-6 hours aside for this assignment.
* Interface styling is not important, so don't spend too much time on it. There is no need to bring in things like Bootstrap or an equivalent.
* Try to make use of built-in Django features where possible and appropriate.
* Remember that this project might contain more bugs than mentioned above. If you encounter any bugs, feel free to fix them and leave a comment in the code to draw attention to them.
* The emails being sent out will contain a link to upload documents. Consider the security implications and design your solution accordingly.
* For RM users, think of ways you can make their lives easier when managing large amounts of document requests – in which ways might they want to view the data?
* Think about the process, flow, and UX for the end-user who uploads the documents — how can you make it as frictionless as possible?

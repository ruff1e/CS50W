let CURRENT_USER_EMAIL;
document.addEventListener('DOMContentLoaded', function() {
  // Use buttons to toggle between views
  document.querySelector('#inbox').addEventListener('click', () => load_mailbox('inbox'));
  document.querySelector('#sent').addEventListener('click', () => load_mailbox('sent'));
  document.querySelector('#archived').addEventListener('click', () => load_mailbox('archive'));
  document.querySelector('#compose').addEventListener('click', compose_email);
  CURRENT_USER_EMAIL = document.querySelector('#user-email').dataset.email;

  // By default, load the inbox
  load_mailbox('inbox');
});



function compose_email() {

  // Show compose view and hide other views
  document.querySelector('#emails-view').style.display = 'none';
  document.querySelector('#compose-view').style.display = 'block';
  document.querySelector('#view-email').style.display = 'none';

  // Clear out composition fields
  document.querySelector('#compose-recipients').value = '';
  document.querySelector('#compose-subject').value = '';
  document.querySelector('#compose-body').value = '';
  document.querySelector('#compose-form').onsubmit = function(event) {
    event.preventDefault();


    var recipients = document.querySelector('#compose-recipients').value
    var subject = document.querySelector('#compose-subject').value
    var body = document.querySelector('#compose-body').value


    fetch('/emails', {
      method: 'POST',
      body: JSON.stringify({
          recipients: recipients,
          subject: subject,
          body: body
      })
    })
    .then(response => response.json())
    .then(result => {
        console.log(result);
    });

    load_mailbox('sent')

  }


}

function load_mailbox(mailbox) {
  
  // Show the mailbox and hide other views
  document.querySelector('#emails-view').style.display = 'block';
  document.querySelector('#compose-view').style.display = 'none';
  document.querySelector('#view-email').style.display = 'none';

  // Show the mailbox name
  document.querySelector('#emails-view').innerHTML = `<h3>${mailbox.charAt(0).toUpperCase() + mailbox.slice(1)}</h3>`;


  fetch(`/emails/${mailbox}` )
  .then(response => response.json())
  .then(emails => { 



    emails.forEach(email => {
    const element = document.createElement('div');
    element.innerHTML = `
    <p>The Email Is From: ${email.sender}</p>
    <p>The Subject: ${email.subject}</p>
    <p>The Message: ${email.body}</p>
    <p>TimeStamp: ${email.timestamp}</p>
    `

    if (email.read) {
      element.style.backgroundColor = "gray";
    }
    else {
      element.style.backgroundColor = "white";
    }


    // if element is clicked send to view_element with the element id

    element.addEventListener('click', () => view_email(email.id));
    document.querySelector('#emails-view').append(element);



    });
    });

}


  function view_email(email_id) {

    
    // display the contents
    // sender, recipients, subject, body timestamp
    // once the email has been clicked change the read to TRUE
    // send a put request with the read=TRUE;
  document.querySelector('#emails-view').style.display = 'none';
  document.querySelector('#compose-view').style.display = 'none';
  document.querySelector('#view-email').style.display = 'block';

  document.querySelector('#view-email').innerHTML = '';

  fetch(`/emails/${email_id}`)
    .then((response) => response.json())
    .then((email) => {
      // Display the email
      const element = document.createElement('div');
      element.innerHTML = `
        <p><strong>From:</strong> ${email.sender}</p>
        <p><strong>To:</strong> ${email.recipients.join(', ')}</p>
        <p><strong>Subject:</strong> ${email.subject}</p>
        <p><strong>Message:</strong> ${email.body}</p>
        <p><strong>Time:</strong> ${email.timestamp}</p>
      `;
      document.querySelector('#view-email').append(element);

      // Mark as read
      fetch(`/emails/${email_id}`, {
        method: 'PUT',
        body: JSON.stringify({ read: true }),
      });

      if (email.sender !== CURRENT_USER_EMAIL) {
        const archiveButton = document.createElement('button');
        archiveButton.className = 'btn btn-sm btn-outline-primary mt-2';
        archiveButton.innerText = email.archived ? 'Unarchive' : 'Archive';

        archiveButton.addEventListener('click', () => {
          fetch(`/emails/${email_id}`, {
            method: 'PUT',
            body: JSON.stringify({
              archived: !email.archived,
            }),
          }).then(() => {
            load_mailbox('inbox');
          });
        });

        document.querySelector('#view-email').append(archiveButton);
      }

      const replyButton = document.createElement('button');
      replyButton.className = 'btn btn-sm btn-outline-success mt-2 ml-2';
      replyButton.innerText = 'Reply';

      replyButton.addEventListener('click', () => {
        compose_email();

        document.querySelector('#compose-recipients').value = email.sender;

        let subject = email.subject;
        if (!subject.startsWith("Re:")) {
          subject = "Re: " + subject;
        }
        document.querySelector('#compose-subject').value = subject;

        document.querySelector('#compose-body').value =
          `\n\nOn ${email.timestamp}, ${email.sender} wrote:\n${email.body}`;
      });

      document.querySelector('#view-email').append(replyButton);
    });
}






// function archive(email_id) {


//   //  put a button for the user to archive/unarchive the email
//   // does not apply to "sent" emails page
//   // 
//   // get the emails id 
//   // send a put request with the email id to /emails/<email_id> 
//   // set the archive = True;
//   // after that load the user's inbox

//   fetch(`/emails/${email_id}`, {
//       method: 'PUT',
//       body: JSON.stringify({
//         archived: true
//       })
//     })

//   load_mailbox('inbox')

// }
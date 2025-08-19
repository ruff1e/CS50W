document.addEventListener("DOMContentLoaded", function() {

    document.querySelector('#followers-link').addEventListener('click', show_followers);
    document.querySelector('#allposts-link').addEventListener('click', show_posts);
    document.querySelector('#profile-link').addEventListener('click', show_profile);
    document.querySelector('#main-link').addEventListener('click', show_main);

    document.querySelector('#submit-post').onsubmit = function(event) {
        event.preventDefault();

        const body = document.querySelector('#post-body').value;


        fetch('/posts', {
            method: "POST",
            body: JSON.stringify({
                posttext: body
            })
        })
        .then(response => response.json())
        .then(result => {
            console.log(result);
            document.querySelector('#post-body').value = '';

        });


    }


});



function show_posts(page=1) {
    document.querySelector('#new-post').style.display = 'none';
    document.querySelector('#view-followers').style.display = 'none';
    document.querySelector("#profile").style.display = "none";
    document.querySelector('#all-posts').style.display = 'block';


    const container = document.querySelector("#all-posts");
    container.innerHTML = "<h3>All Posts</h3>";


    fetch(`/getposts?page=${page}`)
    .then((response) => response.json())
    .then((data) => {
      data.posts.forEach((post) => {
        const element = document.createElement("div");
        element.className = "post";
        element.innerHTML = `
          <p><strong>Post is from: ${post.poster}</strong></p>
          <p>Post: ${post.posttext}</p>
          <p><small>Time: ${post.timeofpost}</small></p>
          <hr>
        `;
        container.appendChild(element);
      });

      // Pagination controls
      const pagination = document.createElement("div");
      pagination.className = "pagination";

      if (data.has_previous) {
        const prevBtn = document.createElement("button");
        prevBtn.innerText = "Previous";
        prevBtn.onclick = () => show_posts(data.current_page - 1);
        pagination.appendChild(prevBtn);
      }

      if (data.has_next) {
        const nextBtn = document.createElement("button");
        nextBtn.innerText = "Next";
        nextBtn.onclick = () => show_posts(data.current_page + 1);
        pagination.appendChild(nextBtn);
      }

      container.appendChild(pagination);
    })
    .catch((error) => console.error("Error loading posts:", error));
}



function show_followers(page=1) {
    document.querySelector("#new-post").style.display = "none";
    document.querySelector("#all-posts").style.display = "none";
    document.querySelector("#view-followers").style.display = "block";
    document.querySelector("#profile").style.display = "none";

    const container = document.querySelector("#view-followers");
    container.innerHTML = "<h3>Feed</h3>";
    
    fetch(`/getfollowing?page=${page}`)
    .then(response => response.json())
    .then(posts => {
        posts.forEach(post => {
        const element = document.createElement("div");
        element.className = "post";
        element.innerHTML = `
          <p><strong>Post is from: ${post.poster}</strong></p>
          <p>Post: ${post.posttext}</p>
          <p><small>Time: ${post.timeofpost}</small></p>
          <hr>
        `;
        container.appendChild(element);
      });
    const pagination = document.createElement("div");
      pagination.className = "pagination";

      if (data.has_previous) {
        const prevBtn = document.createElement("button");
        prevBtn.innerText = "Previous";
        prevBtn.onclick = () => show_posts(data.current_page - 1);
        pagination.appendChild(prevBtn);
      }

      if (data.has_next) {
        const nextBtn = document.createElement("button");
        nextBtn.innerText = "Next";
        nextBtn.onclick = () => show_posts(data.current_page + 1);
        pagination.appendChild(nextBtn);
      }

      container.appendChild(pagination);
    })
    .catch((error) => console.error("Error loading posts:", error));
}


function show_profile() {
    document.querySelector("#new-post").style.display = "none";
    document.querySelector("#all-posts").style.display = "none";
    document.querySelector("#view-followers").style.display = "none";
    document.querySelector("#profile").style.display = "block";


    const container = document.querySelector("#profile");
    container.innerHTML = "<h3>Profile</h3>";


    fetch("/getprofile")
    .then(response  => response.json())
    .then(profile => {
        const element = document.createElement('div');
        element.className = "profile";
        element.innerHTML = `
        <p><strong>Name: ${profile.username}</strong></p>
        <p><strong>Date Joined: ${profile.date_joined}</strong></p>
        `
        container.appendChild(element)
    })

}


function show_main() {
    document.querySelector("#new-post").style.display = "block";
    document.querySelector("#all-posts").style.display = "none";
    document.querySelector("#view-followers").style.display = "none";
    document.querySelector("#profile").style.display = "none";

    document.querySelector('#post-body').value = '';

}
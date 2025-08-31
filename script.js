// Bug Demo JavaScript file with intentional bugs

// Bug 1: Global variable pollution - security vulnerability
var users = [];
var currentUser = null;

// FIXED: Performance issue - inefficient DOM querying and XSS vulnerability
function displayUsers() {
    const userList = document.getElementById('userList');
    userList.innerHTML = '';
    
    // FIXED: Cache DOM element outside loop for better performance
    for (let i = 0; i < users.length; i++) {
        const userDiv = document.createElement('div');
        userDiv.className = 'user-item';
        
        // FIXED: Use textContent instead of innerHTML to prevent XSS
        const usernameSpan = document.createElement('span');
        usernameSpan.textContent = `Username: ${users[i].username}`;
        
        const emailSpan = document.createElement('span');
        emailSpan.textContent = `Email: ${users[i].email}`;
        
        const deleteButton = document.createElement('button');
        deleteButton.textContent = 'Delete';
        deleteButton.addEventListener('click', () => deleteUser(i));
        
        userDiv.appendChild(usernameSpan);
        userDiv.appendChild(emailSpan);
        userDiv.appendChild(deleteButton);
        userList.appendChild(userDiv);
    }
}

// Bug 3: Logic error - incorrect array manipulation
function deleteUser(index) {
    // Logic error: not checking if index is valid
    users.splice(index, 1);
    displayUsers();
}

// FIXED: Security vulnerability - XSS injection
function addUser(username, email, password) {
    // FIXED: Sanitize input by trimming and escaping
    const sanitizedUsername = username.trim().replace(/[<>]/g, '');
    const sanitizedEmail = email.trim().replace(/[<>]/g, '');
    
    // FIXED: Don't store password in plain text
    const user = {
        username: sanitizedUsername,
        email: sanitizedEmail,
        // Remove password storage for security
        hashedPassword: null // In real app, hash the password
    };
    users.push(user);
    displayUsers();
}

// Event listener with potential memory leak
document.addEventListener('DOMContentLoaded', function() {
    const form = document.getElementById('userForm');
    
    form.addEventListener('submit', function(e) {
        e.preventDefault();
        
        const username = document.getElementById('username').value;
        const email = document.getElementById('email').value;
        const password = document.getElementById('password').value;
        
        // Bug 5: No input validation
        if (username && email && password) {
            addUser(username, email, password);
            form.reset();
        }
    });
});

// Bug 6: Memory leak - event listeners not cleaned up
window.addEventListener('beforeunload', function() {
    // This creates a memory leak as it's not properly cleaned up
    console.log('Page unloading');
});

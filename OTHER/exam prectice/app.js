function isPrime(num) {
    if (num <= 1) return false;
    for (let i = 2; i < num; i++) {
      if (num % i === 0) return false;
    }
    return true;
  }
  
  // Example usage:
  const number = 7;
  console.log(number + " is prime: " + isPrime(number));

  

  const str = "Hello World";
console.log(str.substring(0, 5)); // Output: "Hello"


console.log(str.slice(-7)); // Output: "World"


const date = new Date();
console.log(date.getDate()); // Output: Current date (e.g., 27)

let arr = [1, 2, 3, 2, 4 ,5, 6 ,4 ,7];
let visited = {}

for(let i=0; i<arr.length; i++) {
    let count = 0;
    if (!visited[arr[i]]) {
    for(let j=i; j<arr.length; j++) {
        if(arr[i] == arr[j] ) {
            count++
        }
        
    }
    console.log(`${arr[i]} occurs ${count} times`)
    visited[arr[i]] = true;
    }

}
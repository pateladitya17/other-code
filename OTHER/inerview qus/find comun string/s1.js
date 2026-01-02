let str1 = "aditya";
let str2 = "patel aditya";

let longest = "";

for(let i=0; i<str1.length; i++) {
    // console.log(str1[i])
    for (let j = i+1; j <=str1.length; j++) {
        let sub = str1.slice(i, j);
        // console.log(str1[j])
        // console.log(sub)
        if(str2.includes(sub) && sub.length > longest.length) {
            longest = sub;
        }
    }
}



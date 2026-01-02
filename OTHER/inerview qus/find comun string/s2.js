function longestCommonSubstringBrute(str1, str2) {
  let maxLen = 0;
  let result = "";

  for (let i = 0; i < str1.length; i++) {
    for (let j = 0; j < str2.length; j++) {
      let k = 0;

      while (
        (i + k < str1.length) &&
        (j + k < str2.length) &&
        (str1[i + k] === str2[j + k])
      ) {
        k++;
      }

      if (k > maxLen) {
        maxLen = k;
        result = "";
        for (let x = i; x < i + k; x++) {
          result += str1[x];
        }
      }
    }
  }

  return result;
}
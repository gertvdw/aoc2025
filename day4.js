const fs = require('fs');

let input = `..@@.@@@@.
@@@.@.@.@@
@@@@@.@.@@
@.@@@@..@.
@@.@@@@.@@
.@@@@@@@.@
.@.@.@.@@@
@.@@@.@@@@
.@@@@@@@@.
@.@.@@@.@.`;

if (process.argv.length > 2) {
  const filePath = './inputs/day4.txt';
  const data = fs.readFileSync(filePath, 'utf8');
  input = data;
}



const lines = input.split(/\n/).map(line => line.split(''));

const neighbours = (x, y) => {
  // from y-1, x-1 to y+1, x+1
  if (lines[y][x] !== '@') {
    return 99;
  }
  const visited = [];
  const sx = x - 1;
  const sy = y - 1;
  let cnt = 0;

  for (i = 0; i < 3; i++) {
    let cy = sy + i;
    if (cy < 0) {
      continue;
    } else if (cy >= lines.length) {
      continue;
    }

    for (j = 0; j < 3; j++) {
      let cx = sx + j;
      if (cx < 0 || cx > lines[0].length) {
        continue;
      }

      if (cx === x && cy === y) {
        // lines[cy][cx] = "!";
        continue;
      }
      if (visited.includes(`${cx},${cy}`)) {
        continue;
      }
      visited.push(`${cx},${cy}`);
      // console.log(`examine ${cx},${cy}`);
      
      if (lines[cy][cx] === '@') {
        cnt++;
      }
    }
  }
  return cnt;
}

let has_four_rolls = 0;
for (x = 0; x < lines[0].length; x++) {
  for (y = 0; y < lines.length; y++) {
    if (neighbours(x, y) < 4) {
      has_four_rolls++;
    }
  }
}

console.log(`${has_four_rolls} points have fewer than four rolls adjacent`);

// again, but remove the marked rolls each time. 
// go until no more can be removed.

const markAndRemoveRolls = () => {
  let removed = 0;
  for (x = 0; x < lines[0].length; x++) {
    for (y = 0; y < lines.length; y++) {
      if (neighbours(x, y) < 4) {
        // remove this roll
        lines[y][x] = 'x';
        removed++;
      }
    }
  }
  return removed;
}

let madeChanges = true;
let rollsRemoved = 0;
while (madeChanges) {
  const thisRound = markAndRemoveRolls();
  madeChanges = thisRound > 0;
  rollsRemoved += thisRound;
}

console.log(lines.map(line => line.join('')).join('\n'));
console.log(`${rollsRemoved} rolls were removed in total`);


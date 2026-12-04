export function evaluate(n){
 if(!Number.isInteger(n)||n<0||n>15)throw new RangeError('four-bit input required');
 const shifted=n<<1,low=(n+(shifted&15)+1),carry=low>>4,high=(shifted>>4)+carry,odd=(high<<4)|(low&15),even=n>>1;
 return {n,valid:n!==0,select:n&1,low:low&15,carry,high,odd,even,y:n&1?odd:even};
}
export const bits=(n,width)=>n.toString(2).padStart(width,'0');

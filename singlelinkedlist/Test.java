class Test
{
	public static void main(String arg[])
	{
	  int arr[]={5,5,5,8,4,5,5,5,8,8,8,4,2,7,7};
	  int i,j,k,size=arr.length;
	  for(i=0;i<size-1;i++)
	  {
	  	for(j=i+1;j<size;j++)
	  	{
	  		   if(arr[i]==arr[j])
	  		   { 
	  		   	   for(k=j;k<size-1;k++)
	  		   	   {
	  		   	   	 arr[k]=arr[k+1];
	  		   	   }
	  		   	   	 j--;
	  		   	   size--;
	  		   }
	  	}
	  }
	  for(i=0;i<size;i++)
	  {
	  	 System.out.print(arr[i]+" ");
	  }
	}
}
#ifdef NDEBUG
#error Verification requires assertions
#endif
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using U=uint64_t;
bool prime(U n){if(n<2)return false;if(n%2==0)return n==2;if(n%3==0)return n==3;for(U d=5;d<=n/d;d+=6){if(n%d==0||n%(d+2)==0)return false;}return true;}
int main(){ std::vector<U> fs={7,31,4663,37667521,313,4088137,409,3610372009ULL,457,14593,7521721,57887325592525441ULL,13921,5806729,28073057689ULL,2643247,7159513,4073551591ULL}; for(U q:fs)assert(prime(q)); std::vector<U> hp={41,239,8119,47321,1607521,9369319,318281039,63018038201ULL,367296043199ULL}; std::vector<bool> states={true,true,false,false,false,true,false,true,false};for(int i=0;i<hp.size();++i)assert(prime(hp[i])==states[i]);std::cout<<"TRACE345 exact trial divisions all 18 Kp factors and 9 hp primes PASS\n";}

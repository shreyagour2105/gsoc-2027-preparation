#include <assert.h>
#include <stddef.h>
int update(const double *, size_t, size_t, double *, size_t, size_t *);
int main(void) {
    double x[] = {0,77,1,77,9,77,10}, c[] = {0,10,40};
    size_t labels[4];
    assert(update(x,4,2,c,3,labels)==1);
    assert(c[0]==0.5 && c[1]==9.5 && c[2]==40);
    assert(update(x,4,2,c,3,labels)==0);
    assert(labels[0]==0 && labels[1]==0 && labels[2]==1 && labels[3]==1);
    assert(update(x,4,0,c,3,labels)==-1);
}

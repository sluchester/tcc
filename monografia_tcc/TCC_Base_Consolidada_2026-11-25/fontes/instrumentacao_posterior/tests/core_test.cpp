#include "rf_metrics_core.hpp"
#include <cassert>
#include <iostream>
using namespace rfperf;
int main() {
    Trial t;
    assert(!t.start(0));assert(!t.start(201));assert(t.start(100));assert(!t.start(1));
    auto a=t.begin('a',14363809,1000);
    assert(t.submit(a,1100));assert(t.claim(a,1200));assert(!t.claim(a,1300));
    assert(t.finish(a,Result::success,0,201000));
    assert(!t.finish(a,Result::response_error,1,202000));
    assert(t.find(a)->result==Result::success);
    auto b=t.begin('b',14363810,300000);
    assert(t.submit(b,300100));
    assert(t.stop(100));assert(t.phase==Trial::Phase::draining);
    assert(t.begin('a',14363809,400000)==0);
    t.tick(8300000);
    assert(t.find(b)->result==Result::timeout);assert(t.phase==Trial::Phase::finished);
    assert(!t.finish(b,Result::success,0,8400000));
    assert(t.start(2));auto c=t.begin('a',14363809,9000000);
    assert(c>b);assert(!t.find(a));assert(!t.claim(b,9000010));
    assert(t.submit(c,9000100));assert(t.claim(c,9000200));
    assert(t.finish(c,Result::success,0,17000000));
    assert(t.find(c)->result==Result::timeout); // prazo é absoluto, mesmo antes de poll
    assert(t.stop(2));
    assert(t.start(200));
    for (size_t i=0;i<Trial::capacity;++i)t.begin('a',1,20000000);
    assert(t.pending()==8);assert(t.rows[8].result==Result::busy);
    assert(!t.begin('a',1,20000001));assert(t.overflow==1);
    assert(t.recognized==257);assert(t.stop(200));t.tick(28000000);
    assert(t.pending()==0);assert(t.phase==Trial::Phase::finished);
    std::cout<<"core: estados, correlação, timeout, duplicação de callback e limites OK\n";
}

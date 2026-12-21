#pragma once
#include <cstdint>
#include <cstddef>

// Núcleo independente do SDK. O chamador serializa o acesso entre tarefas.
namespace rfperf {
enum class Result : uint8_t { pending, success, send_error, response_error, timeout, binding_error, busy };
inline const char *name(Result r) {
    switch (r) {
    case Result::pending: return "pending";
    case Result::success: return "success";
    case Result::send_error: return "send_error";
    case Result::response_error: return "response_error";
    case Result::timeout: return "timeout";
    case Result::binding_error: return "binding_error";
    case Result::busy: return "busy";
    }
    return "unknown";
}
struct Row {
    uint32_t id=0, code=0, error=0;
    int64_t rf_us=0, request_us=-1, invoke_us=-1, done_us=-1;
    char slot='a';
    Result result=Result::pending;
};
class Trial {
public:
    static constexpr size_t capacity=256;
    static constexpr int64_t timeout_us=8000000;
    enum class Phase { idle, running, draining, finished };
    Row rows[capacity];
    size_t count=0;
    uint32_t planned=0, actual=0, recognized=0, overflow=0, number=0;
    Phase phase=Phase::idle;
    bool start(uint32_t n) {
        if (phase==Phase::running || phase==Phase::draining || n==0 || n>200) return false;
        count=0; recognized=0; overflow=0; actual=0; planned=n; ++number;
        phase=Phase::running;
        return true;
    }
    size_t pending() const {
        size_t n=0;
        for (size_t i=0;i<count;++i) if (rows[i].result==Result::pending) ++n;
        return n;
    }
    uint32_t begin(char slot,uint32_t code,int64_t now) {
        if (phase!=Phase::running) return 0;
        ++recognized;
        if (count==capacity) { ++overflow; return 0; }
        const bool full=pending()>=8;
        Row &r=rows[count++]; r=Row{};
        r.id=++sequence; r.slot=slot; r.code=code; r.rf_us=now;
        if (full) { r.result=Result::busy; r.done_us=now; }
        return r.id;
    }
    Row *find(uint32_t id) {
        for (size_t i=0;i<count;++i) if (rows[i].id==id) return &rows[i];
        return nullptr;
    }
    bool submit(uint32_t id,int64_t now) {
        Row *r=find(id);
        if (!r || r->result!=Result::pending) return false;
        r->request_us=now; return true;
    }
    bool claim(uint32_t id,int64_t now) {
        Row *r=find(id);
        if (!r || r->result!=Result::pending || r->invoke_us>=0) return false;
        if (now-r->rf_us>=timeout_us) { finish(id,Result::timeout,0,now); return false; }
        r->invoke_us=now; return true;
    }
    bool finish(uint32_t id,Result result,uint32_t error,int64_t now) {
        Row *r=find(id);
        if (!r || r->result!=Result::pending) return false;
        if (now-r->rf_us>=timeout_us) { result=Result::timeout; error=0; }
        r->result=result; r->error=error; r->done_us=now;
        settle(); return true;
    }
    void tick(int64_t now) {
        for (size_t i=0;i<count;++i) {
            Row &r=rows[i];
            if (r.result==Result::pending && now-r.rf_us>=timeout_us) {
                r.result=Result::timeout; r.done_us=now;
            }
        }
        settle();
    }
    bool stop(uint32_t n) {
        if (phase!=Phase::running || n==0 || n>10000) return false;
        actual=n; phase=Phase::draining; settle(); return true;
    }
private:
    uint32_t sequence=0; // Não reutilizar IDs ao iniciar novo ensaio neste boot.
    void settle() {
        if (phase==Phase::draining && pending()==0) phase=Phase::finished;
    }
};
}

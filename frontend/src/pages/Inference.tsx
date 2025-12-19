import {useState} from "react";
import {api} from "../api";

export default function Interference(){
    const [prompt, setPrompt] = useState("");
    const [output, setOutput] = useState("");

    const runInference = async() =>{
        const res = await api.post("/inference", {prompt});
        setOutput(res.data.output);
    };

    return(
        <div>
            <textarea onChange={e => setPrompt(e.target.value)} />
            <button onClick={runInference} > Run</button>
            <pre>{output}</pre>    
        </div>

    );
}
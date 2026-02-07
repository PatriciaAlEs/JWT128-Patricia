import React, { useEffect, useState } from "react"
import rigoImageUrl from "../assets/img/rigo-baby.jpg";
import useGlobalReducer from "../hooks/useGlobalReducer.jsx";
import { useNavigate } from "react-router-dom";

export const Private = () => {

    const [load, setLoad] = useState(true)
    const navigate = useNavigate()

    useEffect(() => {
        if (!localStorage.getItem("token")) {
            navigate("/")
        } else {
            setLoad(false)
        }
    }, [])

    return (
        <div className="text-center mt-5">
            { loading ? (
                    <div class="spinner-border text-info" role="status">
                        <span class="visually-hidden">Loading...</span>
                    </div>
                ) : <h1 className="display-4">----- Soy una pagina privada-----</h1>
            }
        </div>
    );
}; 
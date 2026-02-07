import React, { useEffect, useState } from "react"
import rigoImageUrl from "../assets/img/rigo-baby.jpg";
import useGlobalReducer from "../hooks/useGlobalReducer.jsx";
import { login } from "../services/backendServices.js";
import { useNavigate } from "react-router-dom";

export const Home = () => {

	const { store, dispatch } = useGlobalReducer()
	
	const navigate = useNavigate()

	const [user, setUser] = useState({
		email: "",
		password: ""
	})

	const handleChange = (e) =>{
		setUser({...user,
			[e.target.name]: e.target.value})
	}

	const handleSubmit = (e) => {
		e.preventDefault()
		if (!user.email || !user.password){
			alert("All fields required")
		}
		login(user, navigate)
		
		
	}



	const loadMessage = async () => {
		try {
			const backendUrl = import.meta.env.VITE_BACKEND_URL

			if (!backendUrl) throw new Error("VITE_BACKEND_URL is not defined in .env file")

			const response = await fetch(backendUrl + "/api/hello")
			const data = await response.json()

			if (response.ok) dispatch({ type: "set_hello", payload: data.message })

			return data

		} catch (error) {
			if (error.message) throw new Error(
				`Could not fetch the message from the backend.
				Please check if the backend is running and the backend port is public.`
			);
		}

	}

	console.log("Datos del usuario ---> ", user);
	
	useEffect(() => {
		loadMessage()
	}, [])

	return (
		<div className="text-center mt-5">
			<h1 className="display-4">----- Loggin FORM-----</h1>
			<form className="border border-primary rounded p-3 mt-5 w-50 m-auto" onSubmit={handleSubmit} >
				<div className="mb-3">
					<label htmlFor="exampleInputEmail1" className="form-label">Email address</label>
					<input 
					placeholder="Enter your email"
					type="email" 
					className="form-control" 
					id="exampleInputEmail1" 
					aria-describedby="emailHelp"
					name="email"
					value={user.email}
					onChange={handleChange}
					/>
						<div id="emailHelp" className="form-text">We'll never share your email with anyone else.</div>
				</div>
				<div className="mb-3">
					<label htmlFor="exampleInputPassword1" className="form-label">Password</label>
					<input 
					placeholder="Enter your password"
					type="password" 
					className="form-control" 
					id="exampleInputPassword1"
					name="password"
					value={user.password}
					onChange={handleChange}
					/>
				</div>
				<button type="submit" className="btn btn-primary">Submit</button>
			</form>
		</div>
	);
}; 
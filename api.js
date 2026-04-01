import axios from "axios";

const API = "http://localhost:8000";

export const getNetwork = () => axios.get(`${API}/network`);

export const getFraud = () => axios.get(`${API}/fraud`);
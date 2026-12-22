import { mount } from 'svelte';
import './app.css';
import App from './App.svelte';

mount(App, { target: document.getElementById('app') });
document.querySelector('.plain').remove(); // only once the invitation stands (index.html)
